"""Use the historic sheet's embedded print resources when system fonts are absent."""
from io import BytesIO
import re
from pdfminer.pdftypes import resolve1
import pdfplumber
from fontTools.ttLib import TTFont as Sfnt
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable


def sheet_font(reference, name):
    with pdfplumber.open(reference) as doc:
        for ref in resolve1(doc.pages[0].page_obj.resources['Font']).values():
            font = resolve1(ref)
            if font['BaseFont'].name.split('+')[-1] != name:
                continue
            desc = resolve1(font['FontDescriptor'])
            data = resolve1(desc['FontFile2']).get_data()
            codes = resolve1(font['ToUnicode']).get_data()
            # ReportLab's embedded subset uses PDF byte codes. Restore its
            # Unicode mapping in memory to keep dimensions searchable.
            subset = Sfnt(BytesIO(data), recalcTimestamp=False)
            glyphs = subset['cmap'].tables[0].cmap
            table = CmapSubtable.newSubtable(4)
            table.platformID, table.platEncID, table.language = 3, 1, 0
            table.cmap = {int(u,16):glyphs[int(k,16)] for k,u in
                          re.findall(rb'<(..)> <(....)>',codes) if int(u,16) and int(k,16) in glyphs}
            subset['cmap'].tables = [table]
            buf = BytesIO()
            subset.save(buf)
            buf.seek(0)
            return buf
    raise ValueError(f'{name} missing from {reference}. Set OW_FONTS to the original TTF directory.')
