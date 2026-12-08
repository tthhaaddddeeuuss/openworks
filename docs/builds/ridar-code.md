---
title: Ridar code
parent: Ridar
grand_parent: Builds
nav_order: 1
---

# Ridar code listings (v0.1.0)
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

These are the sources referred to in the [Ridar build guide](ridar). They were written on 9 November 2026 and **have not yet been compiled or run on hardware**. Licence: GPL-3.0-or-later, except opendroneid-core-c (Apache-2.0), which `get_deps.sh` downloads.

```
firmware/            PlatformIO project for the XIAO ESP32-S3
  platformio.ini
  get_deps.sh        copies opendroneid-core-c into lib/ and test/ (run once)
  src/main.cpp       radios, track table, ADSBee pass-through, USB output
  src/rid_parse.*    portable Remote ID frame parsing + JSON
  test/host_test.cpp builds frames with the reference encoder and checks the parser
host/ridar_bridge.py laptop/Pi bridge: USB serial -> CoT over UDP
android/             Android app: USB serial -> CoT to ATAK + multicast
```

## Firmware

### firmware/platformio.ini

```ini
[env:xiao_esp32s3]
; pioarduino = community PlatformIO platform with Arduino-ESP32 3.x
platform = https://github.com/pioarduino/platform-espressif32/releases/download/stable/platform-espressif32.zip
board = seeed_xiao_esp32s3
framework = arduino
monitor_speed = 115200
build_flags =
  -DARDUINO_USB_MODE=1          ; native USB-Serial/JTAG (VID 303A, PID 1001)
  -DARDUINO_USB_CDC_ON_BOOT=1   ; Serial = USB port
  -DCONFIG_BT_NIMBLE_EXT_ADV=1  ; BLE 5 extended + coded PHY (long range) scanning
  -DCORE_DEBUG_LEVEL=0          ; keep the USB stream clean
lib_deps =
  h2zero/NimBLE-Arduino @ ^2.1.0
; opendroneid-core-c is vendored into lib/opendroneid by get_deps.sh
```

### firmware/get\_deps.sh

```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
git clone --depth 1 https://github.com/opendroneid/opendroneid-core-c.git "$tmp/odid"
mkdir -p lib/opendroneid
cp "$tmp/odid/libopendroneid/opendroneid.c" "$tmp/odid/libopendroneid/opendroneid.h" lib/opendroneid/
mkdir -p test/odid
cp "$tmp/odid/libopendroneid/"{opendroneid.c,opendroneid.h,wifi.c,odid_wifi.h} test/odid/
cp "$tmp/odid/LICENSE" lib/opendroneid/LICENSE 2>/dev/null || true
rm -rf "$tmp"
```

### firmware/src/rid\_parse.h

```cpp
#pragma once
#include <stddef.h>
#include <stdint.h>
extern "C" {
#include "opendroneid.h"
}

enum RidSource : uint8_t {
  RID_SRC_NONE = 0,
  RID_SRC_BLE4 = 1,       // Bluetooth legacy advertising (one 25-byte message)
  RID_SRC_BLE5 = 2,       // Bluetooth 5 extended / long-range advertising (message pack)
  RID_SRC_WIFI_BEACON = 3,
  RID_SRC_WIFI_NAN = 4,
};

const char *rid_source_name(uint8_t src);
bool rid_parse_ble_adv(const uint8_t *adv, size_t len, ODID_UAS_Data *uas);
bool rid_parse_wifi_frame(const uint8_t *frame, size_t len, ODID_UAS_Data *uas,
                          uint8_t mac_out[6], uint8_t *src);
bool rid_ble_prefilter(const uint8_t *adv, size_t len);
bool rid_wifi_prefilter(const uint8_t *frame, size_t len);
size_t rid_to_json(char *out, size_t cap, uint8_t src, const uint8_t mac[6], int rssi,
                   const ODID_UAS_Data *uas);
bool rid_has_position(const ODID_UAS_Data *uas);
```

### firmware/src/rid\_parse.cpp

```cpp
// Frame layouts follow ASTM F3411 as implemented in opendroneid-core-c (wifi.c):
//   BLE:    AD type 0x16, UUID 0xFFFA (bytes FA FF), app code 0x0D, counter, msg|pack
//   Beacon: vendor IE 221, OUI FA:0B:BC, type 0x0D, counter, message pack
//   NAN:    public action 0x04/0x09, OUI 50:6F:9A type 0x13, attribute 0x03 with
//           service id 88 69 19 9D 92 09, service info = counter + message pack
#include "rid_parse.h"
#include <math.h>
#include <stdio.h>
#include <string.h>

static const uint8_t kAsdStanOui[3] = {0xFA, 0x0B, 0xBC};
static const uint8_t kWfaOui[3] = {0x50, 0x6F, 0x9A};
static const uint8_t kNanServiceId[6] = {0x88, 0x69, 0x19, 0x9D, 0x92, 0x09};
static const uint8_t kNanDest[4] = {0x51, 0x6F, 0x9A, 0x01};

const char *rid_source_name(uint8_t src) {
  switch (src) {
    case RID_SRC_BLE4: return "ble4";
    case RID_SRC_BLE5: return "ble5";
    case RID_SRC_WIFI_BEACON: return "wifi_beacon";
    case RID_SRC_WIFI_NAN: return "wifi_nan";
    default: return "unknown";
  }
}

// Decode one ODID message or a message pack starting at p (n bytes available).
static bool decode_at(const uint8_t *p, size_t n, ODID_UAS_Data *uas) {
  if (n < ODID_MESSAGE_SIZE) return false;
  uint8_t type = p[0] >> 4;
  if (type == ODID_MESSAGETYPE_PACKED) {
    if (n < 3) return false;
    if (p[1] != ODID_MESSAGE_SIZE) return false;
    uint8_t count = p[2];
    if (count == 0 || count > ODID_PACK_MAX_MESSAGES) return false;
    if (n < (size_t)3 + (size_t)count * ODID_MESSAGE_SIZE) return false;
  }
  return decodeOpenDroneID(uas, p) != ODID_MESSAGETYPE_INVALID;
}

bool rid_ble_prefilter(const uint8_t *adv, size_t len) {
  for (size_t i = 0; i + 1 < len;) {
    uint8_t l = adv[i];
    if (l == 0) break;
    if (i + 1 + l > len) break;
    if (l >= 4 && adv[i + 1] == 0x16 && adv[i + 2] == 0xFA && adv[i + 3] == 0xFF &&
        adv[i + 4] == 0x0D)
      return true;
    i += 1 + l;
  }
  return false;
}

bool rid_parse_ble_adv(const uint8_t *adv, size_t len, ODID_UAS_Data *uas) {
  bool ok = false;
  for (size_t i = 0; i + 1 < len;) {
    uint8_t l = adv[i];  // length covers type + data
    if (l == 0) break;
    if (i + 1 + l > len) break;
    const uint8_t *ad = adv + i + 1;  // ad[0] = AD type
    if (l >= 4 && ad[0] == 0x16 && ad[1] == 0xFA && ad[2] == 0xFF && ad[3] == 0x0D) {
      if (l > 5) ok |= decode_at(ad + 5, (size_t)l - 5, uas);  // ad[4] = counter
    }
    i += 1 + l;
  }
  return ok;
}

bool rid_wifi_prefilter(const uint8_t *f, size_t len) {
  if (len < 40) return false;
  if (f[0] == 0xD0) return memcmp(f + 4, kNanDest, 4) == 0;  // NAN action
  if (f[0] != 0x80) return false;                             // beacon
  for (size_t i = 36; i + 6 <= len; i++)
    if (f[i] == 0xDD && f[i + 2] == 0xFA && f[i + 3] == 0x0B && f[i + 4] == 0xBC) return true;
  return false;
}

static bool parse_beacon(const uint8_t *f, size_t len, ODID_UAS_Data *uas) {
  size_t i = 36;  // 24-byte MAC header + 12 bytes fixed fields
  bool ok = false;
  while (i + 2 <= len) {
    uint8_t id = f[i], l = f[i + 1];
    if (i + 2 + l > len) break;
    const uint8_t *ie = f + i + 2;
    if (id == 221 && l >= 5 && memcmp(ie, kAsdStanOui, 3) == 0 && ie[3] == 0x0D)
      ok |= decode_at(ie + 5, (size_t)l - 5, uas);  // ie[4] = counter
    i += 2 + l;
  }
  return ok;
}

static bool parse_nan(const uint8_t *f, size_t len, ODID_UAS_Data *uas) {
  if (memcmp(f + 4, kNanDest, 4) != 0) return false;
  size_t i = 24;
  if (i + 6 > len) return false;
  if (f[i] != 0x04 || f[i + 1] != 0x09) return false;
  if (memcmp(f + i + 2, kWfaOui, 3) != 0 || f[i + 5] != 0x13) return false;
  i += 6;
  bool ok = false;
  while (i + 3 <= len) {
    uint8_t id = f[i];
    uint16_t alen = (uint16_t)(f[i + 1] | (f[i + 2] << 8));
    const uint8_t *body = f + i + 3;
    if (i + 3 + alen > len) break;
    // Service Descriptor: service_id[6] instance requestor control info_len info...
    if (id == 0x03 && alen >= 10 && memcmp(body, kNanServiceId, 6) == 0) {
      uint8_t info_len = body[9];
      if (info_len >= 1 && (size_t)10 + info_len <= alen) {
        const uint8_t *info = body + 10;  // info[0] = counter
        ok |= decode_at(info + 1, (size_t)info_len - 1, uas);
      }
    }
    i += 3 + alen;
  }
  return ok;
}

bool rid_parse_wifi_frame(const uint8_t *f, size_t len, ODID_UAS_Data *uas, uint8_t mac_out[6],
                          uint8_t *src) {
  if (len < 40) return false;
  bool ok = false;
  if (f[0] == 0x80) {
    ok = parse_beacon(f, len, uas);
    if (ok) *src = RID_SRC_WIFI_BEACON;
  } else if (f[0] == 0xD0) {
    ok = parse_nan(f, len, uas);
    if (ok) *src = RID_SRC_WIFI_NAN;
  }
  if (ok) memcpy(mac_out, f + 10, 6);  // addr2 = transmitter
  return ok;
}

bool rid_has_position(const ODID_UAS_Data *u) {
  if (!u->LocationValid) return false;
  double la = u->Location.Latitude, lo = u->Location.Longitude;
  if (la == 0.0 && lo == 0.0) return false;
  return la >= -90 && la <= 90 && lo >= -180 && lo <= 180;
}

static void safe_copy(char *dst, size_t cap, const char *s) {
  size_t j = 0;
  for (size_t i = 0; s[i] && j + 1 < cap; i++) {
    char c = s[i];
    if (c >= 0x20 && c < 0x7F && c != '"' && c != '\\') dst[j++] = c;
  }
  dst[j] = 0;
}

#define APPEND(...)                                                  \
  do {                                                               \
    int _n = snprintf(out + w, cap > w ? cap - w : 0, __VA_ARGS__);  \
    if (_n < 0 || (size_t)_n >= (cap > w ? cap - w : 0)) return 0;   \
    w += (size_t)_n;                                                 \
  } while (0)

size_t rid_to_json(char *out, size_t cap, uint8_t src, const uint8_t mac[6], int rssi,
                   const ODID_UAS_Data *u) {
  size_t w = 0;
  char buf[ODID_STR_SIZE + 2];
  APPEND("{\"t\":\"rid\",\"src\":\"%s\",\"mac\":\"%02X:%02X:%02X:%02X:%02X:%02X\",\"rssi\":%d",
         rid_source_name(src), mac[0], mac[1], mac[2], mac[3], mac[4], mac[5], rssi);
  for (int k = 0; k < ODID_BASIC_ID_MAX_MESSAGES; k++) {
    if (!u->BasicIDValid[k]) continue;
    safe_copy(buf, sizeof buf, u->BasicID[k].UASID);
    if (k == 0)
      APPEND(",\"id\":\"%s\",\"idt\":%d,\"uat\":%d", buf, (int)u->BasicID[k].IDType,
             (int)u->BasicID[k].UAType);
    else
      APPEND(",\"id2\":\"%s\",\"idt2\":%d", buf, (int)u->BasicID[k].IDType);
  }
  if (rid_has_position(u)) {
    const ODID_Location_data &L = u->Location;
    APPEND(",\"lat\":%.7f,\"lon\":%.7f", L.Latitude, L.Longitude);
    if (L.AltitudeGeo > INV_ALT) APPEND(",\"alt\":%.1f", L.AltitudeGeo);
    if (L.AltitudeBaro > INV_ALT) APPEND(",\"altb\":%.1f", L.AltitudeBaro);
    if (L.Height > INV_ALT) APPEND(",\"hgt\":%.1f,\"hgtref\":%d", L.Height, (int)L.HeightType);
    if (L.SpeedHorizontal < INV_SPEED_H) APPEND(",\"spd\":%.2f", L.SpeedHorizontal);
    if (L.SpeedVertical < INV_SPEED_V) APPEND(",\"vs\":%.2f", L.SpeedVertical);
    if (L.Direction < INV_DIR) APPEND(",\"hdg\":%.1f", L.Direction);
    APPEND(",\"st\":%d,\"ts\":%.1f", (int)L.Status, L.TimeStamp);
  }
  if (u->SystemValid) {
    const ODID_System_data &S = u->System;
    if (!(S.OperatorLatitude == 0.0 && S.OperatorLongitude == 0.0))
      APPEND(",\"op_lat\":%.7f,\"op_lon\":%.7f,\"op_loc\":%d", S.OperatorLatitude,
             S.OperatorLongitude, (int)S.OperatorLocationType);
    if (S.OperatorAltitudeGeo > INV_ALT) APPEND(",\"op_alt\":%.1f", S.OperatorAltitudeGeo);
    if (S.ClassificationType == ODID_CLASSIFICATION_TYPE_EU)
      APPEND(",\"eu_cat\":%d,\"eu_cls\":%d", (int)S.CategoryEU, (int)S.ClassEU);
  }
  if (u->OperatorIDValid) {
    safe_copy(buf, sizeof buf, u->OperatorID.OperatorId);
    if (buf[0]) APPEND(",\"op_id\":\"%s\"", buf);
  }
  if (u->SelfIDValid) {
    safe_copy(buf, sizeof buf, u->SelfID.Desc);
    if (buf[0]) APPEND(",\"desc\":\"%s\"", buf);
  }
  APPEND("}");
  return w;
}
```

### firmware/src/main.cpp

```cpp
// Passive Remote ID receiver (Wi-Fi beacon + NAN, BLE 4 + BLE 5 long range) and
// pass-through for ADSBee 1090U aircraft (CSBee on UART). One text line per detection on USB.
#include <Arduino.h>
#include <NimBLEDevice.h>
#include <WiFi.h>
#include <esp_wifi.h>
#include "rid_parse.h"

#define FW_VERSION "0.1.0"
static const int ADSB_RX_PIN = 44;  // D7 <- ADSBee COMMS_UART TX
static const int ADSB_TX_PIN = 43;  // D6 -> ADSBee COMMS_UART RX (optional)
static const uint32_t ADSB_BAUD = 115200;

static const uint8_t WIFI_HOP[] = {6, 1, 6, 11, 6, 3, 6, 9};
static const uint32_t WIFI_DWELL_MS = 250;
static const uint32_t EMIT_MIN_MS = 500;      // max 2 reports/s per drone
static const uint32_t EMIT_NOPOS_MS = 2000;   // ID-only reports every 2 s
static const uint32_t TRACK_TIMEOUT_MS = 60000;
static const int MAX_TRACKS = 16;

struct RawFrame {
  uint8_t kind;  // RidSource for BLE, KIND_WIFI for Wi-Fi
  int8_t rssi;
  uint8_t mac[6];
  uint16_t len;
  uint8_t data[420];
};
static const uint8_t KIND_WIFI = 0xF0;
static QueueHandle_t g_q;
static volatile uint32_t g_dropped = 0;

struct Track {
  bool used;
  uint8_t mac[6];
  uint8_t src;
  int8_t rssi;
  uint32_t last_rx, last_tx;
  ODID_UAS_Data uas;
};
static Track g_tracks[MAX_TRACKS];
static uint32_t g_rid_count = 0, g_adsb_count = 0;

static Track *find_track(const uint8_t mac[6], uint32_t now) {
  Track *oldest = nullptr;
  for (auto &t : g_tracks)
    if (t.used && memcmp(t.mac, mac, 6) == 0) return &t;
  for (auto &t : g_tracks) {
    if (!t.used || now - t.last_rx > TRACK_TIMEOUT_MS) { oldest = &t; break; }
    if (!oldest || t.last_rx < oldest->last_rx) oldest = &t;
  }
  memset(oldest, 0, sizeof(*oldest));
  oldest->used = true;
  memcpy(oldest->mac, mac, 6);
  odid_initUasData(&oldest->uas);
  return oldest;
}

static void wifi_cb(void *buf, wifi_promiscuous_pkt_type_t type) {
  if (type != WIFI_PKT_MGMT) return;
  const wifi_promiscuous_pkt_t *p = (const wifi_promiscuous_pkt_t *)buf;
  uint16_t len = p->rx_ctrl.sig_len;
  if (len > 4) len -= 4;  // drop FCS
  if (!rid_wifi_prefilter(p->payload, len)) return;
  RawFrame r;
  r.kind = KIND_WIFI;
  r.rssi = (int8_t)p->rx_ctrl.rssi;
  memcpy(r.mac, p->payload + 10, 6);
  r.len = len > sizeof(r.data) ? sizeof(r.data) : len;
  memcpy(r.data, p->payload, r.len);
  if (xQueueSend(g_q, &r, 0) != pdTRUE) g_dropped++;
}

class ScanCB : public NimBLEScanCallbacks {
  void onResult(const NimBLEAdvertisedDevice *d) override {
    const std::vector<uint8_t> &pl = d->getPayload();
    if (!rid_ble_prefilter(pl.data(), pl.size())) return;
    RawFrame r;
#if CONFIG_BT_NIMBLE_EXT_ADV
    r.kind = d->isLegacyAdvertisement() ? RID_SRC_BLE4 : RID_SRC_BLE5;
#else
    r.kind = RID_SRC_BLE4;
#endif
    r.rssi = (int8_t)d->getRSSI();
    const uint8_t *a = d->getAddress().getVal();  // little-endian
    for (int i = 0; i < 6; i++) r.mac[i] = a[5 - i];
    r.len = pl.size() > sizeof(r.data) ? sizeof(r.data) : pl.size();
    memcpy(r.data, pl.data(), r.len);
    if (xQueueSend(g_q, &r, 0) != pdTRUE) g_dropped++;
  }
};
static ScanCB g_scan_cb;

static char g_json[640];
static void emit(Track *t, uint32_t now) {
  size_t n = rid_to_json(g_json, sizeof g_json, t->src, t->mac, t->rssi, &t->uas);
  if (n) {
    Serial.write((const uint8_t *)g_json, n);
    Serial.write('\n');
    t->last_tx = now;
    g_rid_count++;
  }
}

static void handle_frame(const RawFrame &r) {
  uint32_t now = millis();
  ODID_UAS_Data tmp;
  odid_initUasData(&tmp);
  uint8_t src = r.kind, mac[6];
  memcpy(mac, r.mac, 6);
  bool ok = (r.kind == KIND_WIFI) ? rid_parse_wifi_frame(r.data, r.len, &tmp, mac, &src)
                                  : rid_parse_ble_adv(r.data, r.len, &tmp);
  if (!ok) return;
  Track *t = find_track(mac, now);
  for (int k = 0; k < ODID_BASIC_ID_MAX_MESSAGES; k++)
    if (tmp.BasicIDValid[k]) { t->uas.BasicID[k] = tmp.BasicID[k]; t->uas.BasicIDValid[k] = 1; }
  if (tmp.LocationValid) { t->uas.Location = tmp.Location; t->uas.LocationValid = 1; }
  if (tmp.SystemValid) { t->uas.System = tmp.System; t->uas.SystemValid = 1; }
  if (tmp.OperatorIDValid) { t->uas.OperatorID = tmp.OperatorID; t->uas.OperatorIDValid = 1; }
  if (tmp.SelfIDValid) { t->uas.SelfID = tmp.SelfID; t->uas.SelfIDValid = 1; }
  t->src = src;
  t->rssi = r.rssi;
  t->last_rx = now;
  uint32_t gap = rid_has_position(&t->uas) ? EMIT_MIN_MS : EMIT_NOPOS_MS;
  if (now - t->last_tx >= gap) emit(t, now);
}

static char g_line[300];
static size_t g_line_len = 0;
static void poll_adsbee() {
  while (Serial1.available()) {
    char c = (char)Serial1.read();
    if (c == '\r') continue;
    if (c == '\n') {
      g_line[g_line_len] = 0;
      if (g_line_len > 4 && strncmp(g_line, "#A:", 3) == 0) {  // Mode S aircraft only
        Serial.write((const uint8_t *)g_line, g_line_len);
        Serial.write('\n');
        g_adsb_count++;
      }
      g_line_len = 0;
    } else if (g_line_len < sizeof(g_line) - 1) {
      g_line[g_line_len++] = c;
    } else {
      g_line_len = 0;
    }
  }
}

void setup() {
  Serial.begin(115200);
#if ARDUINO_USB_MODE
  Serial.setTxTimeoutMs(0);  // never block when the phone is not reading
#endif
  Serial1.setRxBufferSize(4096);
  Serial1.begin(ADSB_BAUD, SERIAL_8N1, ADSB_RX_PIN, ADSB_TX_PIN);
  g_q = xQueueCreate(24, sizeof(RawFrame));

  WiFi.mode(WIFI_STA);  // never connects or scans, so never transmits
  WiFi.disconnect();
  esp_wifi_set_ps(WIFI_PS_NONE);
  wifi_promiscuous_filter_t filt = {};
  filt.filter_mask = WIFI_PROMIS_FILTER_MASK_MGMT;
  esp_wifi_set_promiscuous_filter(&filt);
  esp_wifi_set_promiscuous_rx_cb(&wifi_cb);
  esp_wifi_set_promiscuous(true);
  esp_wifi_set_channel(6, WIFI_SECOND_CHAN_NONE);

  NimBLEDevice::init("");
  NimBLEScan *scan = NimBLEDevice::getScan();
  scan->setScanCallbacks(&g_scan_cb, true);  // want duplicates
  scan->setActiveScan(false);                 // passive: no scan requests
  scan->setMaxResults(0);
  scan->setInterval(100);
  scan->setWindow(100);
#if CONFIG_BT_NIMBLE_EXT_ADV
  scan->setPhy(NimBLEScan::Phy::SCAN_ALL);
#endif
  scan->start(0, false, true);  // scan forever
}

void loop() {
  static uint32_t hop_t = 0, hb_t = 0;
  static size_t hop_i = 0;
  uint32_t now = millis();
  RawFrame r;
  int budget = 8;
  while (budget-- > 0 && xQueueReceive(g_q, &r, 0) == pdTRUE) handle_frame(r);
  poll_adsbee();
  if (now - hop_t >= WIFI_DWELL_MS) {
    hop_t = now;
    hop_i = (hop_i + 1) % sizeof(WIFI_HOP);
    esp_wifi_set_channel(WIFI_HOP[hop_i], WIFI_SECOND_CHAN_NONE);
  }
  if (now - hb_t >= 5000) {
    hb_t = now;
    int active = 0;
    for (auto &t : g_tracks)
      if (t.used && now - t.last_rx < TRACK_TIMEOUT_MS) active++;
    Serial.printf("{\"t\":\"hb\",\"fw\":\"%s\",\"up\":%lu,\"drones\":%d,\"rid\":%lu,\"adsb\":%lu,\"drop\":%lu}\n",
                  FW_VERSION, (unsigned long)(now / 1000), active, (unsigned long)g_rid_count,
                  (unsigned long)g_adsb_count, (unsigned long)g_dropped);
  }
  delay(1);
}
```

The host test (`firmware/test/host_test.cpp`) builds Wi-Fi NAN, Wi-Fi beacon, Bluetooth 4 and Bluetooth 5 frames with `odid_wifi_build_message_pack_*` and `encodeLocationMessage`, then asserts that the parser recovers position, ID, pilot location and operator ID. It is not published here yet.

## Laptop bridge

### host/ridar\_bridge.py

```python
#!/usr/bin/env python3
"""USB serial -> Cursor-on-Target (CoT) over UDP. pip install pyserial"""
import argparse, datetime as dt, json, socket, struct, sys
from xml.sax.saxutils import escape, quoteattr
import serial

FT, KT = 0.3048, 0.514444

def iso(t):
    return t.strftime("%Y-%m-%dT%H:%M:%S.") + f"{t.microsecond // 1000:03d}Z"

def cot(uid, typ, lat, lon, hae, callsign, stale_s, course=None, speed=None, remarks=""):
    now = dt.datetime.now(dt.timezone.utc)
    stale = now + dt.timedelta(seconds=stale_s)
    track = ""
    if course is not None or speed is not None:
        track = f'<track course="{course or 0:.1f}" speed="{speed or 0:.2f}"/>'
    return (
        f'<?xml version="1.0" encoding="UTF-8"?>'
        f'<event version="2.0" uid={quoteattr(uid)} type="{typ}" how="m-g" '
        f'time="{iso(now)}" start="{iso(now)}" stale="{iso(stale)}">'
        f'<point lat="{lat:.7f}" lon="{lon:.7f}" hae="{hae:.1f}" ce="30" le="30"/>'
        f"<detail><contact callsign={quoteattr(callsign)}/>{track}"
        f"<remarks>{escape(remarks)}</remarks></detail></event>"
    ).encode()

def drone_events(d):
    out = []
    rid = d.get("id") or d.get("mac", "unknown")
    short = rid[-6:]
    remarks = (f"Remote ID {rid} via {d.get('src')} RSSI {d.get('rssi')} dBm"
               + (f" | operator {d['op_id']}" if d.get("op_id") else "")
               + (f" | {d['desc']}" if d.get("desc") else "")
               + (f" | height {d['hgt']} m" if "hgt" in d else ""))
    if "lat" in d:
        hae = d.get("alt", d.get("altb", 0.0))
        out.append(cot(f"ridar-uas-{rid}", "a-u-A-M-H-Q", d["lat"], d["lon"], hae,
                       f"UAS {short}", 30, d.get("hdg"), d.get("spd"), remarks))
    if "op_lat" in d:
        out.append(cot(f"ridar-op-{rid}", "a-u-G", d["op_lat"], d["op_lon"],
                       d.get("op_alt", 0.0), f"PILOT {short}", 60, remarks=remarks))
    return out

def csbee_event(line):
    f = line[3:].split(",")
    if len(f) < 11:
        return None
    flags = int(f[1], 16) if f[1] else 0
    if not flags & (1 << 3):  # POSITION_VALID
        return None
    icao, call, squawk = f[0], f[2].strip(), f[3]
    ecat = int(f[4]) if f[4].lstrip("-").isdigit() else 0
    lat, lon = float(f[5]), float(f[6])
    alt_ft = int(f[8]) if flags & (1 << 2) else (int(f[7]) if flags & (1 << 1) else 0)
    course = float(f[9]) if flags & (1 << 4) else None
    speed = float(f[10]) * KT if flags & (1 << 5) else None
    if flags & (1 << 8):
        typ = "a-u-A-M-F"
    elif ecat == 7:
        typ = "a-n-A-C-H"
    elif ecat == 14:
        typ = "a-u-A-M-F-Q"
    else:
        typ = "a-n-A-C-F"
    remarks = f"ADS-B {icao} {call} squawk {squawk} alt {alt_ft} ft cat {ecat}"
    return cot(f"ICAO-{icao}", typ, lat, lon, alt_ft * FT, call or icao, 30, course, speed, remarks)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", required=True)
    ap.add_argument("--target", default="239.2.3.1:6969")
    ap.add_argument("--iface", default="0.0.0.0")
    a = ap.parse_args()
    host, port = a.target.rsplit(":", 1)
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    if host.startswith(("239.", "224.")):
        sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, struct.pack("b", 1))
        sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_IF, socket.inet_aton(a.iface))
    dest = (host, int(port))
    ser = serial.Serial(a.port, 115200, timeout=1)
    while True:
        raw = ser.readline().decode("ascii", "replace").strip()
        events = []
        if raw.startswith("{"):
            try:
                d = json.loads(raw)
            except ValueError:
                continue
            if d.get("t") == "rid":
                events = drone_events(d)
            elif d.get("t") == "hb":
                print(raw, file=sys.stderr)
        elif raw.startswith("#A:"):
            ev = csbee_event(raw)
            events = [ev] if ev else []
        for ev in events:
            sock.sendto(ev, dest)

if __name__ == "__main__":
    main()
```

## Android bridge app

The full project has `settings.gradle.kts`, `app/build.gradle.kts`, the manifest, `res/xml/device_filter.xml`, `MainActivity.kt`, `BridgeService.kt` and `Cot.kt`. These are the key parts; the rest is not published here yet.

### res/xml/device\_filter.xml

```xml
<resources>
    <!-- Espressif ESP32-S3 USB-Serial/JTAG: VID 0x303A (12346), PID 0x1001 (4097) -->
    <usb-device vendor-id="12346" product-id="4097" />
</resources>
```

### AndroidManifest.xml (permissions and service)

```xml
<uses-feature android:name="android.hardware.usb.host" android:required="true" />
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.CHANGE_WIFI_MULTICAST_STATE" />
<uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
<uses-permission android:name="android.permission.FOREGROUND_SERVICE_CONNECTED_DEVICE" />
<uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
<!-- MainActivity also has an intent-filter for USB_DEVICE_ATTACHED + device_filter -->
<service android:name=".BridgeService" android:exported="false"
    android:foregroundServiceType="connectedDevice" />
```

### BridgeService.kt (USB open and line handling)

```kotlin
private fun openUsb() {
    val usb = getSystemService(UsbManager::class.java)
    // ESP32-S3 USB-Serial/JTAG: VID 0x303A, PID 0x1001, standard CDC-ACM.
    val table = UsbSerialProber.getDefaultProbeTable().apply {
        addProduct(0x303A, 0x1001, CdcAcmSerialDriver::class.java)
    }
    val driver = UsbSerialProber(table).findAllDrivers(usb).firstOrNull()
    if (driver == null) { status = "no RIDAR box found"; return }
    if (!usb.hasPermission(driver.device)) { status = "USB permission needed"; return }
    val conn = usb.openDevice(driver.device) ?: run { status = "cannot open USB"; return }
    val p = driver.ports[0]
    p.open(conn)
    p.setParameters(115200, 8, UsbSerialPort.STOPBITS_1, UsbSerialPort.PARITY_NONE)
    p.dtr = true  // the ESP32-S3 CDC only sends while DTR is set
    port = p
    io = SerialInputOutputManager(p, this).also { it.start() }
    status = "connected"
}

private fun handle(l: String) {
    val events: List<String> = try {
        when {
            l.startsWith("{") -> {
                val d = JSONObject(l)
                if (d.optString("t") == "rid") { drones++; Cot.fromRid(d) } else emptyList()
            }
            l.startsWith("#A:") -> Cot.fromCsbee(l)?.let { aircraft++; listOf(it) } ?: emptyList()
            else -> emptyList()
        }
    } catch (e: Exception) { emptyList() }
    if (events.isEmpty()) return
    net.execute {  // TARGETS = 127.0.0.1:4242 (ATAK here) and 239.2.3.1:6969 (team)
        for (ev in events) {
            val bytes = ev.toByteArray()
            for ((a, port) in addrs) {
                try { sock.send(DatagramPacket(bytes, bytes.size, a, port)) } catch (_: Exception) {}
            }
        }
    }
}
```

`Cot.kt` is a line-for-line port of `drone_events` and `csbee_event` from the Python bridge, so the two produce identical CoT.
