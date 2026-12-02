"""PBS-STAND v0.2: plant bioelectricity stand, glass case.

A plant under glass, on a round plinth, like a Wardian case or a museum
cloche. It is made for a plant recording board such as the Backyard Brains
Plant SpikerBox.

  plinth     round, slightly tapered. A drawer bay in the front holds the
             board; a cable channel runs up from the bay into the case. The
             top carries the pot cup and a groove for the clear tube.
  drawer     slides into the bay, with a finger pull and the Boltzmann vent
             row (the family mark).
  tube       BOUGHT clear tube (acrylic or PETG), 150 to 152.4 mm outside, 2.5 to 3 mm wall, cut to
             200 mm (Venus flytrap) or 300 mm (Mimosa). Not printed.
  mesh       BOUGHT copper mesh, rolled inside the tube and tied to the board
             ground, is the shield against mains hum. Optional.
  lid        round cap with the same groove, a ring grid of air holes, and a
             centre bushing for the wire rod.
  rod        BOUGHT 4 mm rod (brass or stainless). It slides in the lid
             bushing and locks with an M3 thumb screw, so the wire clip
             can sit just above the leaf.
  rod-clip   small clip on the rod end with a side-entry wire guide.
  cup-70, cup-85, cup-100   pot cups for a pot base up to 70, 85 or 100 mm.

Open mode (basil, tomato and other large plants): plinth, drawer and cup
only, without the tube and the lid.

All dimensions in millimetres. z = 0 is the table, the plinth axis is z.
"""

import math
import os
import sys

import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))

from common import style  # noqa: E402

DESIGN_ID = "PBS-STAND"
VERSION = "0.2.0"
SOURCE_URL = "github.com/tlcdv/the-hardware"

FIT = 0.2

# Bought clear tube (standard size; cut to height by the seller).
# Sellers sell "6 inch (150 mm)" tubes that are 150.0 or 152.4 mm outside, with a 2.5 or 3 mm wall
# (owner pick 2026-12-02: FWEEK, 150 mm x 2.5 mm, PETG). The grooves take the whole range; three crush
# ribs on the outer groove wall centre the tube.
TUBE_OD = 150.0                  # nominal size used in the views
TUBE_WALL = 2.5
TUBE_OD_RANGE = (150.0, 152.4)
TUBE_WALL_RANGE = (2.5, 3.0)
TUBE_HEIGHTS = {"flytrap": 200.0, "mimosa": 300.0}

# Plinth: a low round body, wider at the top.
PLINTH_D_TOP = 212.0
PLINTH_D_BOTTOM = 200.0
PLINTH_H = 52.0
TOP_R = 4.0                      # rounded top edge
GROOVE_IN = TUBE_OD_RANGE[0] / 2 - TUBE_WALL_RANGE[1] - FIT   # 71.8, smallest tube inside
GROOVE_OUT = TUBE_OD_RANGE[1] / 2 + FIT                         # 76.4, largest tube outside
RIB_R = 75.4                     # inner face of the crush ribs: 0.4 mm play for a 150 mm tube,
                                 # 0.8 mm to crush for a 152.4 mm tube
RIB_W = 1.2                      # rib width (tangential)
RIBS = (90.0, 210.0, 330.0)      # rib angles in degrees
GROOVE_D = 5.0

# Board bay (drawer). Board size is NOT published: estimate, measure later.
BOARD_EST = (80.0, 120.0, 34.0)  # x (width), y (depth), z (height), estimate
BAY_W = BOARD_EST[0] + 2 * 2.0 + 2 * 1.6       # drawer walls + slide fit
BAY_D = 150.0                    # from the front of the plinth
BAY_Z0, BAY_Z1 = 4.0, 4.0 + 2.0 + BOARD_EST[2] + 3.0     # floor .. roof
DRAWER_WALL = 2.0
CHANNEL_D = 12.0
CHANNEL_XY = (0.0, -48.0)        # inside the tube, behind the pot cup

# Pot cups sit in a shallow seat on the plinth top.
SEAT_D = 104.4
SEAT_DEPTH = 2.0
CUP_FOOT_OD = 104.0
CUP_FOOT_T = 3.0
CUP_WALL = 2.0
CUP_H = 30.0
CUPS = {"cup-70": 70.0, "cup-85": 85.0, "cup-100": 100.0}

# Lid.
LID_D = 168.0
LID_T = 10.0
ROD_D = 4.0
ROD_D_NOM = ROD_D
THUMB_SCREW_L = 10.0             # MECCANIXITY M3 x 10 mm knurled thumb screw (owner pick 2026-12-02)
CLAMP = 0.6                      # the screw touches the rod this much before its head seats
BUSH_D = 2 * (THUMB_SCREW_L - CLAMP + ROD_D_NOM / 2)   # 22.8: face to rod 9.4 mm
BUSH_H = 16.0
INSERT_D = 4.0                   # M3 heat-set insert, 5 mm outside x 4 mm long, side of the bushing

# Rod clip.
CLIP_D = 12.0
CLIP_H = 14.0
WIRE_SLOT = 1.6                  # estimate for the recording lead


def _cyl(d, z0, z1, x=0.0, y=0.0):
    return (cq.Workplane("XY").workplane(offset=z0).center(x, y)
            .circle(d / 2).extrude(z1 - z0))


def _box(x0, x1, y0, y1, z0, z1):
    return (cq.Workplane("XY")
            .box(x1 - x0, y1 - y0, z1 - z0, centered=False)
            .translate((x0, y0, z0)))


def _ring(r_in, r_out, z0, z1):
    return _cyl(2 * r_out, z0, z1).cut(_cyl(2 * r_in, z0 - 1, z1 + 1))


def _ribs(z0, z1):
    """three crush ribs on the outer groove wall, from RIB_R out into the wall"""
    out = None
    for a in RIBS:
        rib = (_box(RIB_R, GROOVE_OUT + 0.5, -RIB_W / 2, RIB_W / 2, z0, z1)
               .rotate((0, 0, 0), (0, 0, 1), a))
        out = rib if out is None else out.union(rib)
    return out


def _engrave(part, face, lines, size, dy=0.0):
    wp = part.faces(face).workplane(centerOption="CenterOfBoundBox")
    step = size * 1.6
    y0 = step * (len(lines) - 1) / 2
    for i, line in enumerate(lines):
        text = wp.center(0, dy + y0 - i * step).text(
            line, size, -style.ENGRAVE_DEPTH, combine=False,
            halign="center", valign="center")
        part = part.cut(text)
    return part


# Plinth ----------------------------------------------------------------------

def _plinth_shell(grow=0.0):
    return (cq.Workplane("XY").circle(PLINTH_D_BOTTOM / 2 + grow)
            .workplane(offset=PLINTH_H).circle(PLINTH_D_TOP / 2 + grow)
            .loft())


def build_plinth(variant="store"):
    body = _plinth_shell()
    body = body.faces(">Z").edges().fillet(TOP_R)
    body = body.faces("<Z").edges().chamfer(style.EDGE_CHAMFER)
    top = PLINTH_H
    # Tube groove, pot seat, cable channel.
    body = body.cut(_ring(GROOVE_IN, GROOVE_OUT, top - GROOVE_D, top + 1))
    # crush ribs stop 1 mm under the top, a lead-in for the tube
    body = body.union(_ribs(top - GROOVE_D, top - 1.0))
    body = body.cut(_cyl(SEAT_D, top - SEAT_DEPTH, top + 1))
    cx, cy = CHANNEL_XY
    body = body.cut(_cyl(CHANNEL_D, BAY_Z1 - 1, top + 1, cx, cy))
    # Drawer bay, open at the front.
    r = PLINTH_D_TOP / 2 + 5
    bay = _box(-BAY_W / 2, BAY_W / 2, -r, -r + BAY_D + 5, BAY_Z0, BAY_Z1)
    body = body.cut(bay)
    # Hollow the plinth from below beside the bay (less plastic).
    for side in (-1, 1):
        x0 = BAY_W / 2 + 4.0
        pocket = (_cyl(PLINTH_D_BOTTOM - 16, -1, BAY_Z1)
                  .intersect(_box(min(side * x0, side * 120),
                                  max(side * x0, side * 120),
                                  -120, 120, -2, BAY_Z1)))
        body = body.cut(pocket)
    lines = [f"{DESIGN_ID} v{VERSION}", "CERN-OHL-S-2.0"]
    if variant == "branded":
        lines.append(SOURCE_URL)
    # Text on the bay roof, readable when the drawer is out.
    roof = (cq.Workplane("XY").workplane(offset=BAY_Z1)
            .center(0, -40.0))
    step = 7.0
    for i, line in enumerate(lines):
        t = roof.center(0, -i * step).text(
            line, 4.5, style.ENGRAVE_DEPTH, combine=False,
            halign="center", valign="center")
        body = body.cut(t)
        roof = cq.Workplane("XY").workplane(offset=BAY_Z1).center(0, -40.0)
    return body


def build_drawer():
    """Tray for the board; its front follows the plinth surface."""
    w = BAY_W - 2 * 0.8
    r = PLINTH_D_TOP / 2
    y_front = -r - 1.0
    depth = BAY_D - 8.0
    z0, z1 = BAY_Z0 + FIT, BAY_Z1 - FIT
    tray = _box(-w / 2, w / 2, y_front, y_front + depth, z0, z1 - 6.0)
    inside = _box(-w / 2 + DRAWER_WALL, w / 2 - DRAWER_WALL,
                  y_front + 8.0, y_front + depth - DRAWER_WALL,
                  z0 + 2.0, z1)
    tray = tray.cut(inside)
    # Front: a 3 mm skin that follows the curved plinth surface.
    skin = _plinth_shell().cut(_plinth_shell(-3.0))
    plate = skin.intersect(_box(-w / 2, w / 2, -r - 12, -60.0, z0, z1))
    drawer = tray.union(plate)
    # Cable slot at the back, finger pull on the top edge.
    drawer = drawer.cut(_box(-10, 10, y_front + depth - 4,
                             y_front + depth + 1, z0 + 6, z1))
    # Finger pull: a soft round notch in the top of the front.
    drawer = drawer.cut(cq.Workplane("XZ").workplane(offset=r + 20)
                        .center(0, z1).circle(9.0).extrude(-40.0))
    # Trim everything to the plinth surface, so the front is flush.
    drawer = drawer.intersect(_plinth_shell())
    # Boltzmann vent row through the front plate.
    vents = style.boltzmann_vents(count=11, pitch=3.2, slot_width=1.4,
                                  max_length=14.0, min_length=5.0,
                                  depth=16.0)
    vents = (vents.rotate((0, 0, 0), (1, 0, 0), 90)
             .translate((0, y_front + 10.0, (z0 + z1) / 2 - 3.0)))
    return drawer.cut(vents)


# Cups -----------------------------------------------------------------------

def build_cup(inner_d):
    z0 = PLINTH_H - SEAT_DEPTH
    foot = _cyl(CUP_FOOT_OD, z0, z0 + CUP_FOOT_T)
    wall = _cyl(inner_d + 2 * CUP_WALL, z0 + CUP_FOOT_T,
                z0 + CUP_FOOT_T + CUP_H)
    cup = foot.union(wall).cut(_cyl(inner_d, z0 + CUP_FOOT_T,
                                    z0 + CUP_FOOT_T + CUP_H + 1))
    return cup


# Tube, lid, rod --------------------------------------------------------------

def tube_z(height):
    z0 = PLINTH_H - GROOVE_D
    return z0, z0 + height


def build_tube(height):
    z0, z1 = tube_z(height)
    return _ring(TUBE_OD / 2 - TUBE_WALL, TUBE_OD / 2, z0, z1)


def build_lid(height, variant="store"):
    _, tz1 = tube_z(height)
    z0 = tz1 - GROOVE_D            # the tube top goes 5 mm into the lid
    lid = _cyl(LID_D, z0, z0 + LID_T)
    lid = lid.faces(">Z").edges().fillet(3.0)
    lid = lid.faces("<Z").edges().chamfer(style.EDGE_CHAMFER)
    lid = lid.cut(_ring(GROOVE_IN, GROOVE_OUT, z0 - 1, z0 + GROOVE_D))
    lid = lid.union(_ribs(z0 + 1.0, z0 + GROOVE_D))
    # Ring grid of air holes (two rings).
    for radius, count in ((34.0, 18), (54.0, 28)):
        for i in range(count):
            a = 2 * math.pi * (i + 0.5) / count
            lid = lid.cut(_cyl(4.0, z0 - 1, z0 + LID_T + 1,
                               radius * math.cos(a), radius * math.sin(a)))
    # Centre bushing for the rod, with a side hole for the M3 insert.
    bush = _cyl(BUSH_D, z0 + LID_T - 1, z0 + LID_T + BUSH_H)
    lid = lid.union(bush)
    lid = lid.cut(_cyl(ROD_D + 2 * FIT, z0 - 1, z0 + LID_T + BUSH_H + 1))
    zi = z0 + LID_T + BUSH_H / 2 + 1
    insert = (cq.Workplane("YZ").center(0, zi).circle(INSERT_D / 2)
              .extrude(BUSH_D / 2 + 1))
    lid = lid.cut(insert)
    if variant == "branded":
        mark = style.compass_mark(diameter=13.0).translate(
            (0, -70.0, z0 + LID_T - style.ENGRAVE_DEPTH))
        lid = lid.cut(mark)
    else:
        lid = lid.cut(
            cq.Workplane("XY").workplane(offset=z0 + LID_T).center(0, -70.0)
            .text(DESIGN_ID, 4.5, -style.ENGRAVE_DEPTH, combine=False,
                  halign="center", valign="center"))
    return lid


def clip_z(height):
    """Clip bottom in the views: a little above the cup rim."""
    return PLINTH_H + CUP_H + 25.0 + (height - 200.0) * 0.6


# Etauwe 4 mm 304 stainless rod, 300 mm (owner pick 2026-12-02). The Mimosa version uses it as it
# is; the flytrap version cuts it to 230 mm so less rod stands above the lid.
ROD_LEN = {200.0: 230.0, 300.0: 300.0}
GRIP = 5.0                       # rod kept above the bushing top at the lowest clip position


def bushing_top(height):
    _, tz1 = tube_z(height)
    return tz1 - GROOVE_D + LID_T + BUSH_H


def cup_rim():
    return PLINTH_H - SEAT_DEPTH + CUP_FOOT_T + CUP_H


def build_rod(height):
    z0 = clip_z(height) + 2.0
    return _cyl(ROD_D, z0, z0 + ROD_LEN[height])


def build_rod_clip(z0=0.0):
    clip = _cyl(CLIP_D, z0, z0 + CLIP_H)
    fin = _box(0, 16.0, -2.5, 2.5, z0, z0 + 6.0)
    clip = clip.union(fin).union(_cyl(7.0, z0, z0 + 6.0, x=16.0))
    clip = clip.cut(_cyl(ROD_D + 2 * FIT, z0 + 2.0, z0 + CLIP_H + 1))
    clip = clip.cut(_cyl(WIRE_SLOT + 0.4, z0 - 1, z0 + 7, x=16.0))
    clip = clip.cut(_box(16.0, 22.0, -WIRE_SLOT / 2, WIRE_SLOT / 2,
                         z0 - 1, z0 + 7))
    return clip


def board_proxy():
    """Estimated board block in the drawer (size not published)."""
    w, d, h = BOARD_EST
    r = PLINTH_D_TOP / 2
    y0 = -r - 1.0 + 8.0 + 12.0     # clear of the curved front skin
    z0 = BAY_Z0 + FIT + 2.0 + 0.2
    return _box(-w / 2 + 0.5, w / 2 - 0.5, y0, y0 + d, z0, z0 + h)


# Parts and assembly -----------------------------------------------------------

def build_all():
    parts = {}
    for variant in ("store", "branded"):
        parts[f"plinth-{variant}"] = build_plinth(variant)
        for name, h in TUBE_HEIGHTS.items():
            parts[f"lid-{name}-{variant}"] = build_lid(h, variant)
    parts["drawer"] = build_drawer()
    for name, d in CUPS.items():
        parts[name] = build_cup(d)
    parts["rod-clip"] = build_rod_clip()
    return parts


def assembly(height=200.0, variant="branded", cup="cup-85"):
    return {
        "plinth": build_plinth(variant),
        "drawer": build_drawer(),
        "board": board_proxy(),
        "cup": build_cup(CUPS[cup]),
        "tube": build_tube(height),
        "lid": build_lid(height, variant),
        "rod": build_rod(height),
        "rod-clip": build_rod_clip(clip_z(height)),
    }


PRINT_VOLUME = 250.0


def fit_checks(shapes, overlap, report):
    limit = 0.01
    for height in TUBE_HEIGHTS.values():
        parts = {k: v.val() for k, v in assembly(height, "store").items()}
        names = list(parts)
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                v = overlap(parts[a], parts[b])
                report(f"h{height:.0f} {a}/{b}", v <= limit, f"{v:.3f} mm3")
    # tube range: every OD and wall must sit in the groove; ribs touch only the largest tube
    plinth = shapes["plinth-store"]
    for od in TUBE_OD_RANGE:
        for wall in TUBE_WALL_RANGE:
            z0, z1 = tube_z(200.0)
            t = _ring(od / 2 - wall, od / 2, z0, z1).val()
            v = overlap(plinth, t)
            if od <= 2 * RIB_R:
                report(f"tube {od} x {wall} in plinth groove", v <= limit, f"{v:.3f} mm3")
            else:
                crush = od / 2 - RIB_R
                report(f"tube {od} x {wall}: rib crush", crush <= 1.0, f"{crush:.2f} mm per rib")
    for name in CUPS:
        v = overlap(shapes["plinth-store"], shapes[name])
        report(f"plinth/{name}", v <= limit, f"{v:.3f} mm3")
    for height, length in ROD_LEN.items():
        lowest = bushing_top(height) + GRIP - length - 2.0     # lowest clip bottom
        report(f"rod {length:.0f} mm, clip reaches the cup rim (h{height:.0f})",
               lowest <= cup_rim(), f"clip down to z {lowest:.0f}, rim z {cup_rim():.0f}")
        top = clip_z(height) + 2.0 + length
        report(f"rod {length:.0f} mm, out of the bushing in the view (h{height:.0f})",
               top >= bushing_top(height) + GRIP, f"{top - bushing_top(height):.0f} mm above")
    reach = THUMB_SCREW_L - (BUSH_D / 2 - ROD_D / 2)
    report("M3 x 10 thumb screw reaches the rod", 0.2 <= reach <= 1.5,
           f"{reach:.1f} mm past the rod surface")
    cx, cy = CHANNEL_XY
    inside = math.hypot(cx, cy) + CHANNEL_D / 2 < GROOVE_IN
    report("cable channel inside the tube", inside, "")
    for key, shape in shapes.items():
        bb = shape.BoundingBox()
        m = max(bb.xlen, bb.ylen, bb.zlen)
        report(f"{key} in print volume", m <= PRINT_VOLUME, f"{m:.1f} mm")


# Render views (render.py). Last value: camera-side fill per view, set so the
# device pink measures median value 0.80 (render median #cd3b4b).
FILL = {"hero": 0.42, "tall": 0.37, "exploded": 0.49, "open": 0.13,
        "store": 0.42, "drawer": 0.54}


def render_views():
    keys = {"plinth": "device", "drawer": "device", "cup": "device",
            "lid": "device", "rod-clip": "device", "tube": "glass",
            "rod": "board", "board": "board"}

    def items(asm, skip=()):
        return [(asm[k], keys[k]) for k in asm if k not in skip]
    a200 = assembly(200.0)
    a300 = assembly(300.0, cup="cup-100")
    hero = [(520, -640, 430), (0, 0, 140), (0, 0, 1)]
    tall = [(600, -740, 560), (0, 0, 190), (0, 0, 1)]
    low = [(660, -780, 400), (0, -40, 170), (0, 0, 1)]
    drawer_cam = [(300, -460, 200), (0, -80, 30), (0, 0, 1)]
    exploded = [(a200["plinth"], "device"),
                (a200["drawer"].translate((0, -90, 0)), "device"),
                (a200["board"].translate((0, -90, 0)), "board"),
                (a200["cup"].translate((0, 0, 30)), "device"),
                (a200["tube"].translate((0, 0, 70)), "glass"),
                (a200["lid"].translate((0, 0, 140)), "device"),
                (a200["rod"].translate((0, 0, 140)), "board"),
                (a200["rod-clip"].translate((0, 0, 100)), "device")]
    drawer_out = items(a200, skip=("tube", "lid", "rod", "rod-clip",
                                   "drawer", "board"))
    drawer_out += [(a200["drawer"].translate((0, -70, 0)), "device"),
                   (a200["board"].translate((0, -70, 0)), "board")]
    open_mode = items(a200, skip=("tube", "lid", "rod", "rod-clip"))
    store = items(assembly(200.0, "store"))
    return [("stand-flytrap-branded.png", items(a200), hero, 1.15,
             FILL["hero"]),
            ("stand-mimosa-branded.png", items(a300), tall, 1.1,
             FILL["tall"]),
            ("stand-exploded-branded.png", exploded, low, 1.0,
             FILL["exploded"]),
            ("stand-open-mode.png", open_mode, hero, 1.6, FILL["open"]),
            ("stand-flytrap-store.png", store, hero, 1.15, FILL["store"]),
            ("drawer.png", drawer_out, drawer_cam, 1.3, FILL["drawer"])]
