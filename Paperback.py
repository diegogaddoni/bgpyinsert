from __future__ import annotations

import importlib
import importlib.machinery
import importlib.util
import sys, site, os
from pathlib import Path

#Some debugging info
#print("importlib file:", getattr(importlib, "__file__", "NO __file__"))
#print("dir:", [x for x in dir(importlib) if "machinery" in x])
#print("Executable:", sys.executable)
#print("Site-packages:", site.getsitepackages())

site_packages_path = sys.prefix + "/Lib/site-packages/"
if site_packages_path not in sys.path: sys.path.insert(0, site_packages_path)

from pythonscad import *
from pyboxbuilder import BoxType, Color, LabelMode, LidBuilder, Project, PatternBuilder, PatternType, export, StackableMode, stack, columns, rows, FingerCut, run, LabelFinial, ScoopSide
from dataclasses import dataclass
from typing import ClassVar

from pyboxbuilder.builders._base import BoxBuilder
from pyboxbuilder.enums import BoxType

box_l = 108.5
box_w = 82.0
gap   = 2

h_full  = 44.0
h_14    = 14.0 
h_12    = 12.0 
h_10    = 10.0
h_8     =  8.0
h_24    = 24.0
box_length  = 190.0
box_width   = 190.0
box_of_cubes_length = box_length - box_w * 2 - gap #*2
box_of_cubes_width = box_width - box_w * 2 - gap #*2

use_lid = True
real_dimensions = True

stack1_pos = (0, 0)
stack2_pos = (box_l+gap, 0)
stack3_pos = (0, box_w+gap)
stack4_pos = (box_w+gap, box_l+gap)
box_of_cubes_pos = (box_w+gap, box_w+gap)

if not real_dimensions:
    stack2_pos = (0, box_w+gap)
    stack3_pos = (box_l+gap, (box_w+gap)*2)
    stack4_pos = (0, (box_w+gap)*3)
    box_of_cubes_pos = (0, (box_w+gap)*4)
    box_width = (box_w+gap)*4 + gap*4 +box_of_cubes_width
    box_length = (box_w+gap) 

top_box_type = BoxType.NO_LID
if use_lid:
    top_box_type = BoxType.SLIDING

def _pb_lid(label: str, pattern_type: PatternType = PatternType.HEX) -> LidBuilder:
    if not use_lid:
        return None
    return LidBuilder(
        label_mode=LabelMode.FRAMED,
        frame_color=Color("gold"),
        text_color=Color("black"),
        label_finial=LabelFinial.DIAMOND,
        pattern=PatternBuilder(pattern_type, spacing=8.0),
    ).titled(label)



project = Project(
    "Paperback", 
    game_box_size=(box_length, box_width, 48), 
    export_backend="sdf",
    generate_spacers=True, 
)
project.box(
    top_box_type,
    "Mazzo Iniziale",
    size=(box_l, box_w, h_full),
    position=[stack1_pos[0], stack1_pos[1], 0],
    color=Color("Orange"),
    lid=_pb_lid("Mazzo Iniziale"),

).compartment("Cards", cut=FingerCut.THROUGH_FLOOR)

#Stack 2
project.box(
    top_box_type,
    "Carte 2c",
    size=(box_w, box_l, h_14),
    position=[stack2_pos[0], stack2_pos[1], h_10*3],
    color=Color("Yellow"),
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=False,
    lid=_pb_lid("Carte da 2¢ 3¢ 4¢ 5¢"),
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte 3c",
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=True,
    size=(box_w, box_l, h_10),
    position=[stack2_pos[0], stack2_pos[1], h_10*2],
    color=Color("Yellow")
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte 4c",
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=True,
    no_rotate = False,
    size=(box_w, box_l, h_10),
    position=[stack2_pos[0], stack2_pos[1], h_10],
    color=Color("Yellow")
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte 5c",
    stackable=StackableMode.INSIDE,
    stackable_bottom=False,
    stackable_top=True,
    no_rotate = False,
    size=(box_w, box_l, h_10),
    position=[stack2_pos[0], stack2_pos[1], 0],
    color=Color("Yellow")
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)

#Stack 4
project.box(
    top_box_type,
    "Carte 8c 9c 10c",
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=False,
    size=(box_l, box_w,  h_14),
    position=[stack4_pos[0], stack4_pos[1], h_10*3],
    color=Color("midnightblue"),
    lid=_pb_lid("Carte da 6¢ 7¢ 8¢ 9¢ 10¢\nCarte Attacco"),
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte 7c",
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=True,
    size=(box_l, box_w, h_10),
    position=[stack4_pos[0], stack4_pos[1], h_10*2],
    color=Color("midnightblue")
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte 6c",
    size=(box_l, box_w, h_10),
    position=[stack4_pos[0], stack4_pos[1], h_10],
    color=Color("midnightblue"),
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=True,
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte Attacco",
    stackable=StackableMode.INSIDE,
    stackable_bottom=False,
    stackable_top=True,
    size=(box_l, box_w, h_10),
    position=[stack4_pos[0], stack4_pos[1], 0],
    color=Color("midnightblue")
).compartment("Cards", cut=FingerCut.THROUGH_FLOOR)

#Stack 3
project.box(
    top_box_type,
    "Carte fama",
    size=(box_w, box_l, h_24),
    position = [stack3_pos[0], stack3_pos[1], h_8+h_12],
    color=Color("Green"),
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=False,
    lid=_pb_lid("Carte fama\nCarte comuni\nCarte Potere Tema Premio"),
).compartment("Cards", cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte comuni",
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=True,
    size=(box_w, box_l, h_8),
    position = [stack3_pos[0], stack3_pos[1], h_12],
    color=Color("Green")
).compartment("Cards", cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte Potere Tema Premio",
    stackable=StackableMode.INSIDE,
    stackable_bottom=False,
    stackable_top=True,
    size=(box_w, box_l, h_12),
    position = [stack3_pos[0], stack3_pos[1], 0],
    color=Color("Green")
).compartment("Cards", cut=FingerCut.THROUGH_FLOOR)

# Cube box
cb=project.box(
    BoxType.NO_LID,
    "Cubi",
    size=(box_of_cubes_length, box_of_cubes_width, h_full),
    position=[box_of_cubes_pos[0], box_of_cubes_pos[1], 0],
    color=Color("Red"),
    wall_thickness = 3
)

cb.compartment("Cubi", holds_pieces=False, cut=FingerCut.SCOOP)

cb.finger_hole(ScoopSide.FRONT, width=75.0, offset=-0)
cb.finger_hole(ScoopSide.BACK, width=75.0, offset=0.0)
    
project.show(True)
p = Path(modelpath()).parent.joinpath("output")
print("Path to output directory: " + str(p))
project.export(p)