"""The site's own practice skeleton programs for Paper 1 Sections C and D (skeletons_src/*.py, written for this site).
Each mock Paper 1 uses one of them; questions tagged kind="skelc"/"skeld" and group=<id> are about it."""
import os

_SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skeletons_src")


def _read(name):
    return open(os.path.join(_SRC, name), encoding="utf-8").read().rstrip("\n")


SKELETONS = {
    "TH": {"id": "TH", "title": "Treasure Hunt", "file": "TreasureHunt.py", "code": _read("TreasureHunt.py"),
           "pm": "A one-player game on a 6 × 6 grid of <b>Cell</b> objects. Three treasures and two traps (<b>TrapCell</b>, a subclass of <b>Cell</b>) "
                 "are hidden at random. The player has 10 digs: digging a trap costs two extra digs; an empty square reports the distance to the nearest "
                 "undiscovered treasure (the sum of the row and column differences). Treasure found earlier scores more. Scores are appended to "
                 "<i>highscores.txt</i> and the menu shows the top five, sorted with a bubble sort. The classes are <b>Cell</b>, <b>TrapCell</b>, "
                 "<b>Grid</b> and <b>Game</b>; <b>Main</b> runs the menu."},
    "PD": {"id": "PD", "title": "Parcel Depot", "file": "ParcelDepot.py", "code": _read("ParcelDepot.py"),
           "pm": "A simulation of a parcel depot, run for a chosen number of time steps. Each step, up to three <b>Parcel</b>s arrive and join a "
                 "circular queue (<b>ParcelQueue</b>, capacity 8); parcels that do not fit are turned away. Each <b>Van</b> is then loaded from the "
                 "front of the queue until it is full (5 parcels or 60 kg). Vans are loaded like a stack: every third time step each van delivers the "
                 "parcel loaded last. <b>Depot</b> runs the simulation; a seed makes runs repeatable."},
}
