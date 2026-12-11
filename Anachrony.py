from __future__ import annotations

import importlib
import importlib.machinery
import importlib.util
import sys, site

#Some debugging info
#print("importlib file:", getattr(importlib, "__file__", "NO __file__"))
#print("dir:", [x for x in dir(importlib) if "machinery" in x])
#print("Executable:", sys.executable)
#print("Site-packages:", site.getsitepackages())

site_packages_path = "C:/Users/Diego/Documents/3d Printing/pythonscadvenv/Lib/site-packages/"
if site_packages_path not in sys.path: sys.path.insert(0, site_packages_path)

from pythonscad import *
from pyboxbuilder import BoxType, Color, LabelMode, LidBuilder, Project, PatternBuilder, PatternType, export

# Variabili per le dimensioni dei box e delle scatole
wall_thickness = 1.2;
width = 41; #3 mm in meno del box dei lavoratori ???
length = 41; # 3 mm in meno del box dei lavoratori
lid_thickness = 3;
height = 36.5; # Come box per timeline
fingernail_radius = 10; # radius of the fingernail recess
surround_fingernail_cylinder_radius = 8; # radius of the cylinder that surrounds the fingernail recess

delta = 0.5;

internal_fillet = 2;
internal_rounding = 10;

#Box dimensions
box_width = 250;
box_length = 168 + delta + 169.05; #card_length + delta + coll_length;
box_height = 55; #circa

#Box Edifici (Buildings)
b_length = 217;
b_width = 33; 
b_height = 48;

#Box tessere collasso (collapse tiles)
coll_length = 169.5;
coll_width = 24;
coll_height = b_height;

#Box carte
card_length = 168;
card_width = coll_width;
card_height = b_height; #attualmente 49.5 ma lo faccio uguale a quello degli edifici

#Box linea del tempo (timeline)
timeline_length = 190;  
timeline_width = 75;
timeline_height = 36.5; 

#Victory Points tokens box 
vpt_length = 122;
vpt_width = 31; 
vpt_height = 28;

#Tessere ricerca scientifica (science breakthrough tiles) box
sbt_length = 141;
sbt_width = 72; 
sbt_height = 11;

#Box nuclei energetici (energy cores)
ec_length = vpt_length;
ec_width = vpt_width;
ec_height = coll_height - vpt_height - 5;  # Lasciamo lo spazio per i manuali, che debordano dal box della timeline

#Risorse box
res_length = 150; # Was 168; 
res_width = 30+wall_thickness; #Per lasciare il giusto spazio per i lavoratori
res_height = sbt_height*2; #Was 25.2;


#Player box
pb_length = box_length - sbt_width - timeline_width - b_width - res_width - 5*delta; #115;   
pb_width = 110+2;     
pb_height = timeline_height/2;

#Workers box
w_length = box_length - b_width - vpt_length - pb_length - 4*delta; #217;
w_width = box_width - card_width - res_length - 3*delta; #41; #3 mm in meno del box attuale
w_height = timeline_height; # Come box per timeline
ws_length = 26; #was 30;
ws_width = 20;
ws_top_length = 8;
ws_top_width = 10;

#Water box
water_length = 30;
water_width = 30;
water_height = 2 * sbt_height; #Was 25.2;


project = Project("Anachrony", 
                  game_box_size=(250+10, 168+170, 50), 
                  generate_spacers=False, 
                  #rounding=internal_rounding, 
                  #base_rounding=internal_rounding
            )
coll_box = project.box(
    BoxType.SLIDING,
    "Tessere Collasso",
    color=Color("purple"),    
    size=(coll_length, coll_width, coll_height),  
    lid=LidBuilder(
        label_mode=LabelMode.FRAMED,
        pattern=PatternBuilder(type=PatternType.DENSE_TRIANGLE, spacing=10.0),
        frame_color=Color("gold"),
    ).titled("Tessere collasso"),
)

b_box = project.box(
    BoxType.NO_LID,
    "Tessere Edificio",
    color=Color("purple"),
    size=(b_length, b_width, b_height),  
)


card_box = project.box(
    BoxType.NO_LID,
    "Carte",
    color=Color("purple"),    
    size=(card_length, card_width, card_height),  
)
card_box.compartment("CardA", width_ratio=0.5)
card_box.compartment("CardB", width_ratio=0.5)

timeline_box = project.box(
    BoxType.NO_LID,
    "Linea del tempo",
    color=Color("purple"),    
    size=(timeline_length, timeline_width, timeline_height),  
)
timeline_box.compartment("TL", width_ratio=0.55) #Da verificare
timeline_box.compartment("Dice & Superprogetti", width_ratio=0.45) #Da verificare

coll_box = project.box(
    BoxType.SLIDING,
    "Tessere Collasso",
    color=Color("purple"),    
    size=(coll_length, coll_width, coll_height),  
    lid=LidBuilder(
        label_mode=LabelMode.FRAMED,
        pattern=PatternBuilder(type=PatternType.DENSE_TRIANGLE, spacing=10.0),
        frame_color=Color("gold"),
    ).titled("Tessere collasso"),
)

#tl = timeline_box.compartment("TimeLine", width_ratio=0.55) #### Da verificare
#oth= timeline_box.compartment("D & S", width_ratio=0.55) #### Da verificare
#oth.compartment("Dices",  length_ratio=0.2)  #### Da verificare
#oth.compartment("Superprogetti", length_ratio=0.8) #### Da verificare

vp_box = project.box(
    BoxType.NO_LID,
    "Victory Points",
    color=Color("green"),    
    size=(vpt_length, vpt_width, vpt_height),  
)
## Da inserire spazi tondi (5 pile) con ampi spazi laterali per estrarre i pezzi
for i in range(1, 6):
    vp_box.compartment(f"VP{i}", width_ratio=0.20) #Da verificare

#Tessere ricerca scientifica (science breakthrough tiles) box
for i in range(2):
    rt = project.box(
        BoxType.NO_LID,
        f"Research Tiles {i+1}",
    color=Color("white"),    
    size=(sbt_length, sbt_width, sbt_height),  
    )
    #for j in range(4):
    #    rt.compartments("RT", width_ratio=0.25, length_ratio=0.25) #Da verificare

#Box nuclei energetici (energy cores)
ec_box = project.box(
    BoxType.SLIDING,
    "Energy Cores",
    color=Color("purple"),    
    size=(ec_length, ec_width, ec_height),  
    lid=LidBuilder(
        label_mode=LabelMode.FRAMED,
        pattern=PatternBuilder(type=PatternType.DENSE_TRIANGLE, spacing=10.0),
        frame_color=Color("White"),
    ).titled("Energy Cores"),
)
for i in range(1, 5):
    ec_box.compartment(f"VP{i}", width_ratio=0.25) #Da verificare

#Risorse 
res_box = project.box(
    BoxType.SLIDING,
    "Resources",
    color=Color("purple"),    
    size=(res_length, res_width, res_height),  
    lid=LidBuilder(
        label_mode=LabelMode.FRAMED,
        pattern=PatternBuilder(type=PatternType.DENSE_TRIANGLE, spacing=10.0),
        frame_color=Color("gold"),
    ).titled("Resources"),
)
for i in range(1, 5):
    res_box.compartment(f"VP{i}", width_ratio=0.25) #Da verificare


#Player box
for i in range(4):
    pb = project.box(
        BoxType.NO_LID,
        f"Player {i+1}",
        color=Color("blue"),    
        size=(pb_length, pb_width, pb_height),  
        lid=LidBuilder(
            label_mode=LabelMode.FRAMED,
            pattern=PatternBuilder(type=PatternType.DENSE_TRIANGLE, spacing=10.0),
            frame_color=Color("gold"),
        ).titled(f"Player {i+1}")
    )
    #Come vanno suddivisi?


#Workers box
w_box = project.box(
    BoxType.SLIDING,
    "Workers",
    color=Color("green"),    
    size=(w_length, w_width, w_height),  
    lid=LidBuilder(
        label_mode=LabelMode.FRAMED,
        pattern=PatternBuilder(type=PatternType.DENSE_TRIANGLE, spacing=10.0),
        frame_color=Color("gold"),
    ).titled("Lavoratori"),
)
# Da dividere

#Risorse 
water_box = project.box(
    BoxType.SLIDING,
    "Water",
    color=Color("blue"),
    size=(water_length, water_width, water_height),
    lid=LidBuilder(
        label_mode=LabelMode.FRAMED,
        pattern=PatternBuilder(type=PatternType.DENSE_TRIANGLE, spacing=10.0),
        frame_color=Color("gold"),
    ).titled("Water"),
)
######
#module drop(r=10, h=5) {
#    m=[1,2,3,5];
#    color("blue") linear_extrude(height = h) supershape(m1=1, n1=0.55, r=r);
#}

project.show(show_lids=False)
#project.export("C:\\Users\\Diego\\Documents\\3d Printing\\bgpynsert\\output/")

# Stampa i metodi/attributi disponibili sull'oggetto PyOpenSCAD
# print([m for m in dir(b_box) if not m.startswith("__")])
