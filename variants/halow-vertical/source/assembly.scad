// HaLow B. Keep ../files beside source. Press F5 and set 'separate' to
// explode the purchased envelopes. Only sled.stl is a manufacturing part.
separate = 0;    // [0:0.1:1]
case_walls = false;
ups_turned = false;
rear = 7;       // measured from inside wall to back of sled
$fn=36;
t=1.6;
X=47;
ups=t+25;
pi=t+5;
hat=pi+1.6+11;
step=22*separate;
brass="#d9b45a";
steel="#b6bac0";
assert(rear>=4.5 && rear<=9);
module post(x,y,z,h){
    color(brass) translate([x,y,z]) difference(){
        cylinder(d=4.5,h=h);
        translate([0,0,-0.1]) cylinder(d=2.7,h=h+0.2);
    }
}
module board(y,z,len,col){
    color(col) translate([X-28,y,z]) difference(){
        linear_extrude(1.6) translate([3,3]) offset(r=3) square([50,len-6]);
        for(a=[3.5,52.5],b=[3.5,61.5])
            translate([a,b,-0.1]) cylinder(d=2.9,h=1.8);
    }
}
module block(p,s,c){color(c) translate(p) cube(s);}
if(case_walls){
    // Simplified wall and slot limits. Bosses and end panels omitted.
    for(z=[-rear-1.65,49.70-rear]) %translate([-2.05,-1,z]) cube([103,220,1.65]);
    for(u=[-2.05,99.45]) %translate([u,-1,-rear]) cube([1.5,220,49.7]);
    for(u=[-.55,96.95],z=[-1.7,1.8]) block([u,-1,z],[2.5,220,1.5],steel);
}
color("#3a3a3e") import("../files/sled.stl",convexity=30);
for(u=[22.5,71.5],v=[115.5,173.5]){
    post(u,v,t,5);
    post(u,v,pi+1.6+step,11);
}
translate([0,0,step]){
    board(112,pi,85,"#156953");
    for(u=[20,39,57]) block([u,178.5,pi+1.6],[15,20.5,16],steel);
    block([69,119,pi+1.6],[7,8,3.5],steel);
}
translate([0,0,2*step]){
    board(112,hat,65,"#253938");
    block([37,115,hat+1.6],[32,9,5],"#242429");
    block([38,120,hat+6.6],[30,51,1.2],"#153527");
    block([42,131,hat+8],[22,30,3.5],steel);
    color(brass) translate([59,158,hat+11.5]) cylinder(d=4,h=2);
}
translate([X,56.5,0]) rotate([0,0,ups_turned?180:0]) translate([-X,-56.5,0]){
    for(u=[22.5,71.5],v=[17.5,75.5]) post(u,v,t,25);
    for(u=[36,58])
        color("#448476") translate([u,21.5,ups-12.5+step]) rotate([-90,0,0]) cylinder(d=21,h=70);
    for(v=[16.6,92.4])
        block([25,v,ups-23.8+step],[44,4,23.8],"#18191c");
    board(14,ups+2*step,85,"#22588e");
    %translate([19,14,ups+1.6+2*step]) cube([56,85,10.4]);
}
