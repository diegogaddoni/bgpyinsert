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

site_packages_path = sys.prefix + "/Lib/site-packages/"
if site_packages_path not in sys.path: sys.path.insert(0, site_packages_path)

from pythonscad import *
from pyboxbuilder import BoxType, Color, LabelMode, LidBuilder, Project, PatternBuilder, PatternType, export, StackableMode, stack, columns, rows, FingerCut, run
from dataclasses import dataclass
from typing import ClassVar

from pyboxbuilder.builders._base import BoxBuilder
from pyboxbuilder.enums import BoxType

box_l = 108.5
box_w = 82.0
gap   = 2

h_full  = 44.0
h_14    = 14.0 
h_10    = 10.0
h_8     =  8.0
h_24    = 24.0

project = Project(
    "Paperback", 
    game_box_size=(190, 190, 48), 
    generate_spacers=True, 
)
project.box(
    BoxType.SLIDING,
    "Mazzo Iniziale",
    size=(box_l, box_w, h_full),
    position=[0, 0, 0],
    color=Color("Orange"),
    lid=LidBuilder(
        label_mode=LabelMode.FRAMED,
        frame_color=Color("gold"),
        text_color=Color("black"),
        pattern=PatternBuilder(PatternType.HEX, spacing=8.0),
    ).titled("Mazzo Iniziale"),
).compartment("Cards", cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.SLIDING,
    "Carte 2¢",
    size=(box_w, box_l, h_14),
    position=[box_l+gap, 0, h_10*3],
    color=Color("Yellow"),
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=False,
    lid=LidBuilder(
        label_mode=LabelMode.FRAMED,
        frame_color=Color("gold"),
        text_color=Color("white"),
        pattern=PatternBuilder(PatternType.HEX, spacing=8.0),
    ).titled("Carte da 2¢ 3¢ 4¢ 5¢"),
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte 3¢",
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=True,
    size=(box_w, box_l, h_10),
    position=[box_l+gap, 0, h_10*2],
    color=Color("Yellow")
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte 4¢",
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=True,
    no_rotate = False,
    size=(box_w, box_l, h_10),
    position=[box_l+gap, 0, h_10],
    color=Color("Yellow")
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte 5¢",
    stackable=StackableMode.INSIDE,
    stackable_bottom=False,
    stackable_top=True,
    no_rotate = False,
    size=(box_w, box_l, h_10),
    position=[box_l+gap, 0, 0],
    color=Color("Yellow")
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte 8¢ 9¢ 10¢",
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=False,
    size=(box_l, box_w,  h_14),
    position=[0, box_w+gap, h_10*3],
    color=Color("midnightblue"),
    lid=LidBuilder(
        label_mode=LabelMode.FRAMED,
        frame_color=Color("gold"),
        text_color=Color("white"),
        pattern=PatternBuilder(PatternType.HEX, spacing=8.0),
    ).titled("Carte da 6¢ 7¢ 8¢ 9¢ 10¢\nCarte Attacco"),
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte 7¢",
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=True,
    size=(box_l, box_w, h_10),
    position=[0, box_w+gap, h_10*2],
    color=Color("midnightblue")
).compartment("Cards", is_card=True, cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.SLIDING,
    "Carte 6¢",
    size=(box_l, box_w, h_10),
    position=[0, box_w+gap, h_10],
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
    position=[0, box_w+gap, 0],
    color=Color("midnightblue")
).compartment("Cards", cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.SLIDING,
    "Carte fama",
    size=(box_w, box_l, h_24),
    position = [box_w+gap,box_l+gap, h_8+h_14],
    color=Color("Green"),
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=False,
    lid=LidBuilder(
        label_mode=LabelMode.FRAMED,
        frame_color=Color("gold"),
        text_color=Color("white"),
        pattern=PatternBuilder(PatternType.HEX, spacing=8.0),
    ).titled("Carte fama\nCarte comuni\nCarte Potere Tema Premio"),
).compartment("Cards", cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte comuni",
    stackable=StackableMode.INSIDE,
    stackable_bottom=True,
    stackable_top=True,
    size=(box_w, box_l, h_8),
    position = [box_w+gap,box_l+gap, h_14],
    color=Color("Green")
).compartment("Cards", cut=FingerCut.THROUGH_FLOOR)
project.box(
    BoxType.NO_LID,
    "Carte Potere Tema Premio",
    stackable=StackableMode.INSIDE,
    stackable_bottom=False,
    stackable_top=True,
    size=(box_w, box_l, h_14),
    position = [box_w+gap,box_l+gap, 0],
    color=Color("Green")
).compartment("Cards", cut=FingerCut.THROUGH_FLOOR)


project.show(True)
#project.export("C:\\Users\\Diego\\Documents\\3d Printing\\bgpynsert\\output/")
