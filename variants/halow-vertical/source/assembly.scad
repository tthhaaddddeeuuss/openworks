// OpenWorks HaLow vertical A. In OpenSCAD, open this file and press F5.
// Manufacturing solids come from the actual STL exports. All other bodies
// are removable sizing references. Units mm, antenna +Y, components +Z.
exploded = 0;         // [0:0.1:1]
case_walls = false;
reference_boards = true;
rail_rear = 8;        // measure from inner rear wall to back face of frame
drop = 5;             // measured between plate faces
battery_posts = 24;
pi_posts = 4;
hat_posts = 11;
$fn = 40;

x = 34; pi_y = 121; ups_y = 16;
tray_front = rail_rear - drop;
frame_front = rail_rear + 1.6;
ups = tray_front + battery_posts;
pi = frame_front + pi_posts;
hat = pi + 1.6 + hat_posts;
sep = 22 * exploded;
brass = "#DFAB52";
metal = "#B7C7CA";
dark = "#172D40";
assert(tray_front-2 >= 0.5, "Check tray back and flush fasteners");
assert(ups+11.1 <= 39.64-0.8, "Check UPS and pogo height");
assert(hat+12.1 <= 39.64-0.8, "Check radio stack");

module post(cx,cy,z,h) {
    color(brass) translate([cx,cy,z]) difference() {
        cylinder(h=h,d=4.5);
        translate([0,0,-0.1]) cylinder(h=h+0.2,d=2.7);
    }
}
module board(y,z,len,col) {
    color(col) translate([x-28,y,z]) difference() {
        linear_extrude(1.6) translate([3,3]) offset(r=3) square([50,len-6]);
        for (u=[3.5,52.5], v=[3.5,61.5])
            translate([u,v,-0.1]) cylinder(h=1.8,d=3);
    }
}
module block(p,s,c) { color(c) translate(p) cube(s); }

// Straight walls and two guide lands only. No bosses, end plates or other ribs.
if (case_walls) {
    for(z=[-1.5,40.02]) %translate([-2,-1,z]) cube([78,230,1.5]);
    for(u=[-2,74.5]) %translate([u,-1,0]) cube([1.5,230,40.02]);
    for(u=[-0.5,72], z=[rail_rear-1.7,rail_rear+1.8])
        block([u,-1,z],[2.5,230,1.5],metal);
}
color("#345369") translate([0,0,rail_rear]) import("../files/frame.stl",convexity=20);
color("#80B4BE") translate([x-28,ups_y-15,tray_front-2-sep]) import("../files/tray.stl",convexity=12);
for (u=[x-19,x+19], v=[7,110]) post(u,v,tray_front-sep/2,drop);

if (reference_boards) {
    for (u=[x-24.5,x+24.5], v=[3.5,61.5]) {
        post(u,ups_y+v,tray_front,battery_posts);
        post(u,pi_y+v,frame_front+sep/2,pi_posts);
        post(u,pi_y+v,pi+1.6+1.5*sep,hat_posts);
    }
    translate([0,0,sep]) {
        board(pi_y,pi,85,"#156953");
        for (u=[8,26.5,44.5]) block([u,188,pi+1.6],[15,20,16],metal);
        block([56,128,pi+1.6],[7,8,3.5],metal);
        // Space allocation, including socket projection. No harness modeled.
        block([63,126,pi+1],[7,12,5],"#E9763C");
        board(ups_y,ups,85,"#2763A5");
        for(u=[x-11,x+11])
            color("#E4773C") translate([u,ups_y+7.5,ups-12])
                rotate([-90,0,0]) cylinder(d=21,h=70);
        for(v=[ups_y+3,ups_y+77.5])
            block([x-22,v,ups-23.3],[44,4.5,23.3],dark);
        // Transparent keep-out covers all electronics, pins and insulation.
        %translate([x-28,ups_y,ups+1.6]) cube([56,85,9.5]);
    }
    translate([0,0,2*sep]) {
        board(pi_y,hat,65,"#179074");
        block([17,128,hat+1.6],[32,51,5],dark);
        block([22,144,hat+6.6],[22,30,3.5],metal);
        color(brass) translate([39,172,hat+10.1]) cylinder(d=4,h=2);
    }
}
