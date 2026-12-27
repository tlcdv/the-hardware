"""Open EEG band v0.3, 3 channels, wireless, side pods, sizes S, M and L.

A closed ring on the circumference line of the 10-20 map (10 % above the
nasion and the inion). It is the low-cost sister of the 16-channel EEG
headset frame in ../eeg-headset-frame and uses the same head model, the
same hub and the same electrode carrier.

The whole ring is one smooth loft. Its cross-section is a superellipse (a
rounded lens) whose width, thickness and height change along the ring: wide
and thin at the forehead, a collar at each joint, two pods above and behind
the ears, a firm arc at the back. The ring is cut into four printed parts:

  front           soft band (TPU 95A), Fp1, Fpz and Fp2 sockets for snap
                  electrodes, a lead channel inside, a tongue at each end.
  pod-board       left pod (PETG): the board. Sockets for the two tongues,
                  the earclip lead hole.
  pod-battery     right pod (PETG): the LiPo cell.
  rear            rigid arc (PETG) with hubs at O1 and O2, a lead channel to
                  both pods, a tongue at each end.
  cover-board-*   pod covers. The board cover has the Boltzmann vents (and the
  cover-battery   compass mark on the branded variant).
  carrier         the electrode carrier of the EEG frame. Print 2.

Each tongue sits in a socket of the pod and is held by two short M3
self-tapping screws, one from the top edge and one from the bottom edge.
They stop before the lead channel in the middle of the band. The channel is
open to the head side through a narrow mouth, so the leads are laid in, not pushed
through. In the rear arc it goes around the hubs at O1 and O2, because the
carriers fill the hubs. The battery lead runs from the right pod through the
rear arc to the board in the left pod.

Board: Upside Down Labs Neuro PlayGround Lite (NPG Lite), 3 channels,
ESP32-C6, Bluetooth LE, Adafruit Feather form factor. The maker publishes no
drawing: the outline and holes are the Feather standard (ESTIMATE). The
room above the board is 7 mm (ESTIMATE): base board only, no Playmate.
The maker says the battery input has no polarity protection.

Variant B (wired): an Arduino Nano ESP32 in the left pod and 3 BioAmp EXG
Pill boards in the right pod, on foam tape. Outline proxies only.

Recording only. Battery only. Not a medical device. No stimulation.

Coordinates: x to the front, y to the left, z up, millimetres. The origin
is the centre of the reference plane.
"""

import importlib.util
import math
import os
import sys

import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))

from common import style  # noqa: E402


def _load_frame():
    path = os.path.join(HERE, "..", "eeg-headset-frame", "design.py")
    spec = importlib.util.spec_from_file_location("eeg_frame_design", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


frame = _load_frame()

DESIGN_ID = "EEGB"
VERSION = "0.3.0"
SOURCE_URL = "github.com/tlcdv/the-hardware"

SIZES = frame.SIZES
V = cq.Vector

RING_THETA = 72.0
ELECTRODES = {"Fp1": 18.0, "Fpz": 0.0, "Fp2": -18.0,
              "O1": 162.0, "O2": 198.0}
FRONT_SITES = ("Fp1", "Fpz", "Fp2")
REAR_SITES = ("O1", "O2")

# Ring shape, as functions of the angle from the front (degrees).
POD_PHI = 100.0          # pod centres, left (+) board, right (-) battery
POD_HALF = 36.0          # pod influence, centre to zero
POD_PLATEAU = 21.0       # full pod size, centre to edge
SPLIT_FRONT = 64.0       # front | pod
SPLIT_REAR = 136.0       # pod | rear
COLLAR_HALF = 9.0
COLLAR_T = 3.0           # extra thickness at a joint
COLLAR_W = 3.0           # extra width at a joint
FRONT_W, SIDE_W, REAR_W = 25.0, 17.0, 16.0
FRONT_T, REAR_T = 4.6, 6.0
FRONT_GAP, REAR_GAP = 0.5, 3.0   # inner face above the scalp
POD_W, POD_T, POD_GAP, POD_LIFT = 36.0, 19.0, 2.0, 5.0
SUPER = 3.2              # superellipse exponent of the cross-section
STEP = 3.0               # degrees between loft sections
NPTS = 40                # points per section

# Joints.
TONGUE_INSET = 1.3
TONGUE_LEN = 8.0         # degrees
JOINT_CLEAR = 0.2
TONGUE_COLLAR = 1.0      # the tongue keeps the full collar section
SCREW_PILOT_D = 2.6      # M3 x 8 self-tapping, two for each joint
SCREW_LENGTH = 8.0
SCREW_STOP = 2.3         # end of the hole, from the centre of the channel

# Lead channel.
CHANNEL_D = 2.4          # front band, up to 3 thin leads
REAR_CHANNEL_D = 3.2     # rear arc and pods, 4 leads up to 1.3 mm
LEAD_TOLERANCE = 0.2     # least free width is the channel width minus this
SLIT_W = 1.6             # opening to the head side
# The rear channel goes around each hub inside a boss.
HUB_BOSS_D = 28.0
DETOUR = 9.4             # channel axis below the hub axis
DETOUR_HALF = 10.0       # half length of the detour along the band

# Front sockets for snap electrodes.
STUD_D = 4.6             # 4 mm snap stud
SNAP_CB = (12.0, 2.6)    # lead snap connector, counterbore d, depth
PAD_RECESS = (20.0, 0.6)  # inner recess for the electrode disc

# Board pod (left), local frame at the pod centre: x along the ring,
# y up across the band, z out of the head (z = 0 on the scalp).
INCH = 25.4
BOARD = (2.0 * INCH, 0.9 * INCH, 1.6)       # Feather 50.8 x 22.86
BOARD_HOLES = (2.0 * INCH / 2 - 0.1 * INCH, 0.9 * INCH / 2 - 0.1 * INCH)
POD_FLOOR_TOP = POD_GAP + 2.4
BATTERY_FLOOR_TOP = POD_GAP + 3.5   # the wider cavity needs a higher floor
POST_H = 2.0
POST_D, POST_PILOT_D = 4.5, 2.1
POST_PILOT_DEPTH = 3.4   # M2.5 x 4 goes 2.4 mm into the post
COMPONENT_SPACE = 7.0    # ESTIMATE
BOARD_CAVITY = (58.0, 26.0)
COVER_PLANE = 15.0       # covers are the part of the pod above this
COVER_LEDGE = 6.0        # cover overlaps the wall at both ends
COVER_SCREW = (2.4, 1.7)  # M2: clearance, pilot
COVER_SCREW_Y = 5.0      # beside the lead channel, one on each side of it
COVER_SCREW_LENGTH = 8.0
EAR_LEAD_D = 3.5
# Battery pod (right): 1S pouch cell up to 8 x 30 x 40 mm (503035 to 803040).
BATTERY = (35.0, 30.0, 5.0)                 # model: 503035
BATTERY_CAVITY = (42.0, 31.0)
BATTERY_FLOOR = 1.0      # foam pad under the cell
# Variant B proxies.
PILL = (25.4, 10.0, 4.0)      # BioAmp EXG Pill 2.54 x 1.00 cm (maker README)
NANO = (45.0, 18.0, 6.0)      # Arduino Nano ESP32 outline, ESTIMATE


# ---------------------------------------------------------------- shape

def _smooth(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def _bump(d, half, plateau):
    """1 inside the plateau, smooth fall to 0 at `half`."""
    d = abs(d)
    if d <= plateau:
        return 1.0
    return 1.0 - _smooth((d - plateau) / (half - plateau))


def _wrap(phi):
    return (phi + 180.0) % 360.0 - 180.0


def profile(phi, pods=True, collar=None):
    """(width, thickness, gap, lift) of the ring at `phi`. `collar` sets the
    joint thickening (0 to 1) instead of the position."""
    a = abs(_wrap(phi))
    back = _smooth((a - 60.0) / 80.0)
    w = FRONT_W + (SIDE_W - FRONT_W) * _smooth(a / 60.0)
    w += (REAR_W - SIDE_W) * back
    t = FRONT_T + (REAR_T - FRONT_T) * back
    gap = FRONT_GAP + (REAR_GAP - FRONT_GAP) * back
    c = max(_bump(a - SPLIT_FRONT, COLLAR_HALF, 1.5),
            _bump(a - SPLIT_REAR, COLLAR_HALF, 1.5))
    if collar is not None:
        c = collar
    w += COLLAR_W * c
    t += COLLAR_T * c
    lift = 0.0
    if pods:
        p = _bump(a - POD_PHI, POD_HALF, POD_PLATEAU)
        w += (POD_W - w) * p
        t += (POD_T - t) * p
        # The gap changes after the sockets, so their inner wall stays thick.
        gap += (POD_GAP - gap) * _bump(a - POD_PHI, 27.0, POD_PLATEAU)
        lift = POD_LIFT * p
    return w, t, gap, lift


def surface(size, phi, theta=RING_THETA):
    return frame.surface(size, theta, phi)


def ring_frame(size, phi):
    """Scalp point, outward normal, tangent (toward larger phi), up."""
    p, n = surface(size, phi)
    q, _ = surface(size, phi + 0.5)
    t = q - p
    t = (t - n * t.dot(n)).normalized()
    up = n.cross(t).normalized()
    if up.z < 0:
        up = up * -1
    return p, n, t, up


def _section(size, phi, inset=0.0, pods=True, extra=0.0, collar=None):
    w, t, gap, lift = profile(phi, pods, collar)
    w, t, gap = w - 2 * inset + 2 * extra, t - 2 * inset + 2 * extra, \
        gap + inset - extra
    p, n, _, up = ring_frame(size, phi)
    c = p + up * lift + n * (gap + t / 2)
    pts = []
    for k in range(NPTS):
        ang = 2 * math.pi * k / NPTS
        cu, su = math.cos(ang), math.sin(ang)
        u = math.copysign(abs(cu) ** (2 / SUPER), cu) * w / 2
        v = math.copysign(abs(su) ** (2 / SUPER), su) * t / 2
        pts.append(c + up * u + n * v)
    return cq.Wire.assembleEdges([cq.Edge.makeSpline(pts, periodic=True)])


def _loft(size, phi0, phi1, **kw):
    count = max(2, int(round(abs(phi1 - phi0) / STEP)) + 1)
    wires = [_section(size, phi0 + (phi1 - phi0) * i / (count - 1), **kw)
             for i in range(count)]
    return cq.Solid.makeLoft(wires, False)


def _centre(size, phi):
    """Centre of the lead channel at `phi`. It follows the band and the
    tongues, then rises into the pod cavity after the end of the tongue."""
    p, n, _, up = ring_frame(size, phi)
    a = abs(_wrap(phi))
    into_pod = min(a - SPLIT_FRONT, SPLIT_REAR - a)
    # Middle of the tongue in the joint, then a slow change to the middle of
    # the plain band: a fast change bends the leads against the wall.
    collar = 1.0 if into_pod > 0 else _bump(into_pod, 11.0, 3.0)
    _, t0, g0, _ = profile(phi, False, collar)
    _, t1, g1, lift = profile(phi)
    f = _smooth((into_pod - TONGUE_LEN - 1.0) / 9.0)
    z = (1 - f) * (g0 + t0 / 2) + f * (g1 + t1 / 2)
    return p + up * (lift * f - _detour(size, phi)) + n * z


def _detour(size, phi):
    """How far the rear channel moves down to pass a hub."""
    out = 0.0
    p, _ = surface(size, phi)
    for name in REAR_SITES:
        q, _ = surface(size, ELECTRODES[name])
        x = (p - q).Length / DETOUR_HALF
        out = max(out, DETOUR * math.exp(-0.7 * x ** 4))
    return out


def _lead_angles(phi0, phi1):
    """Angles for the lead channel from phi0 to phi1: 1 degree apart in the
    bends (hub detours, joints, rise into a pod), 4 degrees apart on plain band. Every
    caller gets the same angles, so the channel and its check agree."""
    lo, hi = min(phi0, phi1), max(phi0, phi1)
    angles = [lo]
    for k in range(math.ceil(lo + 0.3), math.floor(hi - 0.3) + 1):
        a = abs(_wrap(k))
        in_detour = abs(a - ELECTRODES["O1"]) < 13.0
        in_pod = SPLIT_FRONT + TONGUE_LEN < a < SPLIT_REAR - TONGUE_LEN
        in_joint = min(abs(a - SPLIT_FRONT), abs(a - SPLIT_REAR)) < 12.0
        if in_detour or in_pod or in_joint or k % 4 == 0:
            angles.append(float(k))
    angles.append(hi)
    return angles if phi0 < phi1 else angles[::-1]


def _centre_path(size, phi0, phi1):
    return [_centre(size, phi) for phi in _lead_angles(phi0, phi1)]


def _channel(size, phi0, phi1, d=CHANNEL_D):
    pts = _centre_path(size, phi0, phi1)
    path = cq.Wire.assembleEdges([cq.Edge.makeSpline(pts)])
    t0 = path.tangentAt(0)
    circle = cq.Wire.makeCircle(d / 2, pts[0], t0)
    return cq.Solid.sweep(circle, [], path, True, True)


def _groove(size, phi0, phi1, d=CHANNEL_D):
    """Lead channel that is open to the head side: a square channel of width
    `d` with a narrow mouth, so the leads snap in. One loft, because separate
    cuts for the channel and the mouth give invalid shapes in OCCT."""
    r, m = d / 2, SLIT_W / 2
    outline = [(r, r), (-r, r), (-r, -r), (-m, -r - 0.5), (-m, -8.0),
               (m, -8.0), (m, -r - 0.5), (r, -r)]
    wires = []
    for phi in _lead_angles(phi0, phi1):
        _, n, _, _ = ring_frame(size, phi)
        c = _centre(size, phi)
        t = _centre(size, phi + 0.2) - _centre(size, phi - 0.2)
        side = n.cross(t).normalized()
        wires.append(cq.Wire.makePolygon(
            [c + side * x + n * z for x, z in outline], close=True))
    return cq.Solid.makeLoft(wires, True)


def _wp(shape):
    return cq.Workplane("XY").add(shape.clean())


# ----------------------------------------------------------------- joints

def _tongue(size, split, toward, extra=0.0):
    """Tongue from the part on one side of `split`, reaching TONGUE_LEN
    degrees into the pod in direction `toward` (+1 or -1)."""
    start = split - toward * 2.0
    end = split + toward * (TONGUE_LEN + (1.0 if extra else 0.0))
    return _loft(size, start, end, inset=TONGUE_INSET, pods=False,
                 extra=extra, collar=TONGUE_COLLAR)


def _joint_screws(size, phi, d=SCREW_PILOT_D, start=SCREW_STOP, length=20.0):
    """The two screw holes of a joint, from the band edges toward the
    channel. Each hole ends `start` mm from the centre of the channel."""
    _, _, _, up = ring_frame(size, phi)
    c = _centre(size, phi)
    return [cq.Solid.makeCylinder(d / 2, length, c + up * (s * start), up * s)
            for s in (1, -1)]


JOINTS = ((SPLIT_FRONT, 1), (-SPLIT_FRONT, -1),
          (SPLIT_REAR, -1), (-SPLIT_REAR, 1))


def _screw_phi(split, toward):
    return split + toward * TONGUE_LEN / 2


# ------------------------------------------------------------------ parts

def _pod_plane(size, side):
    phi = side * POD_PHI
    p, n, t, up = ring_frame(size, phi)
    _, _, _, lift = profile(phi)
    return cq.Plane(origin=p + up * lift, xDir=t, normal=n)


def _local(shape, plane):
    return shape.moved(cq.Location(plane))


def _box(x, y, z0, z1):
    return (cq.Workplane("XY").workplane(offset=z0).rect(x, y)
            .extrude(z1 - z0).val())


def _rbox(x, y, z0, z1, r=3.0):
    return (cq.Workplane("XY").workplane(offset=z0).rect(x, y)
            .extrude(z1 - z0).edges("|Z").fillet(r).val())


def _cavity(side):
    cx, cy = BOARD_CAVITY if side == 1 else BATTERY_CAVITY
    floor = POD_FLOOR_TOP if side == 1 else BATTERY_FLOOR_TOP
    return _rbox(cx, cy, floor, 60.0)


def _cover_region(side):
    cx, cy = BOARD_CAVITY if side == 1 else BATTERY_CAVITY
    return _rbox(cx + 2 * COVER_LEDGE, cy - 2 * JOINT_CLEAR, COVER_PLANE,
                 60.0, r=2.0)


def _cover_cut(side):
    cx, cy = BOARD_CAVITY if side == 1 else BATTERY_CAVITY
    return _rbox(cx + 2 * COVER_LEDGE + 2 * JOINT_CLEAR, cy, COVER_PLANE,
                 60.0, r=2.0)


def _cover_screws(side, pilot):
    cx, _ = BOARD_CAVITY if side == 1 else BATTERY_CAVITY
    d = COVER_SCREW[1] if pilot else COVER_SCREW[0]
    z0 = COVER_PLANE - 7 if pilot else COVER_PLANE - 1
    out = []
    for sx in (1, -1):
        out.append(cq.Solid.makeCylinder(
            d / 2, 40, V(sx * (cx / 2 + COVER_LEDGE / 2), sx * COVER_SCREW_Y,
                         z0), V(0, 0, 1)))
    return out


def _pod_raw(size, side):
    a0, a1 = (SPLIT_FRONT, SPLIT_REAR)
    if side == 1:
        return _loft(size, a0, a1)
    return _loft(size, -a1, -a0)


def build_pod(size, side):
    plane = _pod_plane(size, side)
    shape = _pod_raw(size, side)
    shape = shape.cut(_local(_cover_cut(side), plane))
    shape = shape.cut(_local(_cavity(side), plane))
    for split, toward in JOINTS:
        if (split > 0) == (side == 1):
            shape = shape.cut(_tongue(size, split, toward,
                                      extra=JOINT_CLEAR))
            for hole in _joint_screws(size, _screw_phi(split, toward)):
                shape = shape.cut(hole)
    shape = shape.cut(_channel(size, side * (SPLIT_FRONT - 1),
                               side * (SPLIT_REAR + 1), REAR_CHANNEL_D))
    for s in _cover_screws(side, True):
        shape = shape.cut(_local(s, plane))
    if side == 1:
        hx, hy = BOARD_HOLES
        posts = []
        for sx in (1, -1):
            for sy in (1, -1):
                post = (cq.Workplane("XY").workplane(offset=POD_FLOOR_TOP - 0.5)
                        .center(sx * hx, sy * hy).circle(POST_D / 2)
                        .extrude(POST_H + 0.5).val())
                shape = shape.fuse(_local(post, plane))
                top = POD_FLOOR_TOP + POST_H
                pilot = cq.Solid.makeCylinder(
                    POST_PILOT_D / 2, POST_PILOT_DEPTH + 1,
                    V(sx * hx, sy * hy, top - POST_PILOT_DEPTH))
                shape = shape.cut(_local(pilot, plane))
        lead = cq.Solid.makeCylinder(EAR_LEAD_D / 2, 30,
                                     V(14.0, 0, POD_FLOOR_TOP + 3.5),
                                     V(0, -1, 0))
        shape = shape.cut(_local(lead, plane))
        label = (cq.Workplane("XY").workplane(offset=POD_FLOOR_TOP - 0.6)
                 .center(0, 0)
                 .text(f"{DESIGN_ID}-{VERSION} CERN-OHL-S-2.0", 2.6, 0.7,
                       combine=False, halign="center", valign="center")
                 .val())
        shape = shape.cut(_local(label, plane))
    return _wp(shape)


def _outer_z(shape, plane, x, y):
    """Height of the outer surface above local (x, y)."""
    probe = cq.Solid.makeCylinder(0.3, 60, V(x, y, 0), V(0, 0, 1))
    common = shape.intersect(_local(probe, plane))
    bb = common.BoundingBox()
    centre = plane.toLocalCoords(V((bb.xmin + bb.xmax) / 2,
                                   (bb.ymin + bb.ymax) / 2, bb.zmax))
    top = 0.0
    for v in common.Vertices():
        top = max(top, plane.toLocalCoords(v.Center()).z)
    return top if top else centre.z


def build_cover(size, side, variant="store"):
    plane = _pod_plane(size, side)
    raw = _pod_raw(size, side)
    cover = raw.intersect(_local(_cover_region(side), plane))
    for s in _cover_screws(side, False):
        cover = cover.cut(_local(s, plane))
    if side == 1:
        shift = -7.0 if variant == "branded" else 0.0
        vents = style.boltzmann_vents(count=11, pitch=3.0, slot_width=1.6,
                                      max_length=18.0, min_length=7.0,
                                      depth=40).val()
        cover = cover.cut(_local(vents.translate(V(shift, 0, COVER_PLANE - 1)),
                                 plane))
        if variant == "branded":
            x = BOARD_CAVITY[0] / 2 - 8.0
            top = _outer_z(raw, plane, x, 0.0)
            mark = style.compass_mark(diameter=13.0, depth=20).val()
            # Tilt the mark with the curved cover, so all of it is engraved.
            rise = (_outer_z(raw, plane, x + 5.0, 0.0)
                    - _outer_z(raw, plane, x - 5.0, 0.0))
            mark = mark.rotate(V(0, 0, 0), V(0, 1, 0),
                               -math.degrees(math.atan2(rise, 10.0)))
            mark = mark.translate(V(x, 0, top - style.ENGRAVE_DEPTH))
            cover = cover.cut(_local(mark, plane))
    return _wp(cover)


def build_front(size):
    shape = _loft(size, -SPLIT_FRONT, SPLIT_FRONT)
    for split, toward in JOINTS[:2]:
        shape = shape.fuse(_tongue(size, split, toward))
        for hole in _joint_screws(size, _screw_phi(split, toward)):
            shape = shape.cut(hole)
    ends = (-SPLIT_FRONT - TONGUE_LEN - 0.5, SPLIT_FRONT + TONGUE_LEN + 0.5)
    shape = shape.cut(_groove(size, *ends))
    for name in FRONT_SITES:
        p, n, t, up = ring_frame(size, ELECTRODES[name])
        w, th, gap, _ = profile(ELECTRODES[name])
        plane = cq.Plane(origin=p, xDir=t, normal=n)
        stud = cq.Solid.makeCylinder(STUD_D / 2, 20, V(0, 0, -2), V(0, 0, 1))
        cb = cq.Solid.makeCylinder(SNAP_CB[0] / 2, 20,
                                   V(0, 0, gap + th - SNAP_CB[1]), V(0, 0, 1))
        pad = cq.Solid.makeCylinder(PAD_RECESS[0] / 2, PAD_RECESS[1] + 2,
                                    V(0, 0, gap + PAD_RECESS[1] - 2 - 0.01),
                                    V(0, 0, 1))
        for c in (stud, cb, pad):
            shape = shape.cut(_local(c, plane))
        # The lead channel must not split the wall that holds the snap stud.
        low, high = gap + PAD_RECESS[1], gap + th - SNAP_CB[1]
        web = cq.Solid.makeCylinder(SNAP_CB[0] / 2 + 0.3, high - low,
                                    V(0, 0, low), V(0, 0, 1)).cut(stud)
        shape = shape.fuse(_local(web, plane))
    return _wp(shape)


def _across(n):
    """Up direction square to a hub axis, for the lock screw. A screw along
    plain z would run into the hub flange."""
    return (V(0, 0, 1) - n * n.z).normalized()


def build_rear(size):
    shape = _loft(size, SPLIT_REAR, 360.0 - SPLIT_REAR)
    hubs, cuts = [], []
    for name in REAR_SITES:
        c, n = frame.hub_frame(size, RING_THETA, ELECTRODES[name])
        hubs.append(frame._hub(c, n))
        # Boss from the inner face of the arc up into the hub: it carries the
        # load around the bore and holds the channel detour.
        low = REAR_GAP + 0.1
        high = frame.HUB_OFFSET - frame.HUB_LENGTH / 2 + 2.0
        hubs.append(frame._cyl(HUB_BOSS_D, high - low,
                               c - n * (frame.HUB_OFFSET - low), n))
        cuts.append(frame._cyl(frame.BORE_D,
                               frame.HUB_OFFSET + frame.HUB_LENGTH / 2 + 4,
                               c - n * (frame.HUB_OFFSET + 2), n))
        up = _across(n)
        cuts.append(frame._cyl(frame.SET_SCREW_PILOT_D, 10,
                               c + up * (frame.HUB_D / 2 + 3), up * -1))
        # lead hole from the outer face into the channel, beside the hub
        phi = ELECTRODES[name] + (8.0 if name == "O1" else -8.0)
        p, nn, _, _ = ring_frame(size, phi)
        _, t, gap, _ = profile(phi)
        cuts.append(cq.Solid.makeCylinder(1.4, t, p + nn * (gap + t / 2), nn))
    for h in hubs:
        shape = shape.fuse(h)
    for split, toward in JOINTS[2:]:
        shape = shape.fuse(_tongue(size, split, toward))
        for hole in _joint_screws(size, _screw_phi(split, toward)):
            shape = shape.cut(hole)
    ends = (SPLIT_REAR - TONGUE_LEN - 0.5,
            360.0 - SPLIT_REAR + TONGUE_LEN + 0.5)
    shape = shape.cut(_groove(size, *ends, REAR_CHANNEL_D))
    for c in cuts:
        shape = shape.cut(c)
    shape = _engrave_hub_names(shape, size)
    return _wp(shape)


def _engrave_hub_names(shape, size):
    for name in REAR_SITES:
        c, n = frame.hub_frame(size, RING_THETA, ELECTRODES[name])
        top = c + n * (frame.HUB_LENGTH / 2)
        plane = cq.Plane(origin=top, xDir=V(0, 1, 0).cross(n).normalized()
                         if abs(n.y) < 0.99 else V(1, 0, 0), normal=n)
        text = (cq.Workplane("XY").workplane(offset=-frame.LABEL_SIZE * 0.2)
                .center(0, frame.LABEL_RADIUS)
                .text(name, frame.LABEL_SIZE, 1.0, combine=False,
                      halign="center", valign="center").val())
        shape = shape.cut(_local(text, plane))
    return shape


def build_board_proxy(size):
    z = POD_FLOOR_TOP + POST_H
    bx, by, bt = BOARD
    board = _box(bx, by, z, z + bt).fuse(
        _box(bx - 8.0, by - 4.0, z + bt, z + bt + COMPONENT_SPACE - 0.5))
    return _wp(_local(board, _pod_plane(size, 1)))


def build_battery_proxy(size):
    bx, by, bz = BATTERY
    z = BATTERY_FLOOR_TOP + BATTERY_FLOOR
    return _wp(_local(_box(bx, by, z, z + bz),
                      _pod_plane(size, -1)))


def build_variant_b_proxies(size):
    px, py, pz = PILL
    pills = None
    for i in (-1, 0, 1):
        p = _box(px, py, BATTERY_FLOOR_TOP, BATTERY_FLOOR_TOP + pz).translate(
            V(0, i * (py + 0.4), 0))
        pills = p if pills is None else pills.fuse(p)
    nx, ny, nz = NANO
    z = POD_FLOOR_TOP + POST_H
    nano = _box(nx, ny, z, z + nz)
    return (_wp(_local(pills, _pod_plane(size, -1))),
            _wp(_local(nano, _pod_plane(size, 1))))


def build_carrier():
    return frame.build_carrier()


def place_carrier(size, name):
    return frame.place_carrier(size, RING_THETA, ELECTRODES[name])


def build_cover_print(side, variant="store"):
    """A cover for the print file, outer face up, in its own frame."""
    cover = build_cover("M", side, variant).val()
    plane = _pod_plane("M", side)
    inv = cq.Location(plane).inverse
    return _wp(cover.moved(inv))


def build_all():
    parts = {"carrier": build_carrier()}
    for variant in ("store", "branded"):
        parts[f"cover-board-{variant}"] = build_cover_print(1, variant)
    parts["cover-battery"] = build_cover_print(-1)
    for size in SIZES:
        parts[f"{size}-front"] = build_front(size)
        parts[f"{size}-pod-board"] = build_pod(size, 1)
        parts[f"{size}-pod-battery"] = build_pod(size, -1)
        parts[f"{size}-rear"] = build_rear(size)
    return parts


# -------------------------------------------------------------- fit checks

BED = 250.0
MIN_POD_CLEAR = 0.3     # the pod ends meet the front band, which touches
MIN_REAR_CLEAR = 2.5
MIN_WALL = 1.2


def _grown(shape, d):
    bb = shape.BoundingBox()
    return cq.Solid.makeBox(bb.xlen + 2 * d, bb.ylen + 2 * d, bb.zlen + 2 * d,
                            V(bb.xmin - d, bb.ymin - d, bb.zmin - d))


def lead_clearance(size, phi0, phi1, things, step=0.5):
    """Smallest distance from the middle of the lead channel to `things`,
    and the angle where it is. Distances of points, because an overlap of a
    swept lead with these lofts gives wrong volumes in OCCT."""
    count = int(round((phi1 - phi0) / step))
    boxes = [(x, x.BoundingBox()) for x in things]
    best = (1e9, phi0)
    for i in range(count + 1):
        phi = phi0 + (phi1 - phi0) * i / count
        p = _centre(size, phi)
        point = cq.Vertex.makeVertex(*p.toTuple())
        for x, bb in boxes:
            # A box farther away than the best distance cannot improve it.
            if math.hypot(max(bb.xmin - p.x, p.x - bb.xmax, 0.0),
                          max(bb.ymin - p.y, p.y - bb.ymax, 0.0),
                          max(bb.zmin - p.z, p.z - bb.zmax, 0.0)) < best[0]:
                best = min(best, (point.distance(x), phi))
    return best


def _check_leads(size, shapes, report):
    """Free space around the leads in every channel, with all screws and
    carriers in place."""
    pb, pc = shapes[f"{size}-pod-board"], shapes[f"{size}-pod-battery"]
    screws = []
    for split, toward in JOINTS:
        phi = _screw_phi(split, toward)
        w = profile(phi)[0]
        tip = w / 2 - SCREW_LENGTH
        report(f"{size} joint {split:.0f} screw tip to lead",
               tip - REAR_CHANNEL_D / 2 >= 0.5,
               f"{tip - REAR_CHANNEL_D / 2:.1f} mm")
        screws += _joint_screws(size, phi, 3.0, tip, SCREW_LENGTH)
    carriers = [place_carrier(size, n).val() for n in REAR_SITES]
    routes = {
        "front to board": ((ELECTRODES["Fp1"] + 6.0, SPLIT_FRONT + 18.0),
                           CHANNEL_D,
                           [shapes[f"{size}-front"], pb]),
        "battery to board": ((SPLIT_REAR - 18.0, 360.0 - SPLIT_REAR + 18.0),
                             REAR_CHANNEL_D, [shapes[f"{size}-rear"], pb, pc]),
    }
    for label, ((phi0, phi1), d, parts) in routes.items():
        free, phi = lead_clearance(size, phi0, phi1, parts + screws + carriers)
        report(f"{size} lead path {label}", 2 * free >= d - LEAD_TOLERANCE,
               f"{2 * free:.2f} mm free at {phi:.0f} deg")
    _check_cover_screws(size, report)


def _check_cover_screws(size, report):
    """The cover screws stay beside the lead channel and do not reach the
    bottom of their holes."""
    for side, label in ((1, "board"), (-1, "battery")):
        plane, raw = _pod_plane(size, side), _pod_raw(size, side)
        cx, _ = BOARD_CAVITY if side == 1 else BATTERY_CAVITY
        screws, tips = [], []
        for sx in (1, -1):
            x, y = sx * (cx / 2 + COVER_LEDGE / 2), sx * COVER_SCREW_Y
            tips.append(_outer_z(raw, plane, x, y) - COVER_SCREW_LENGTH)
            screws.append(_local(cq.Solid.makeCylinder(
                1.0, COVER_SCREW_LENGTH, V(x, y, tips[-1]), V(0, 0, 1)),
                plane))
        ends = sorted((side * SPLIT_FRONT, side * SPLIT_REAR))
        wall = lead_clearance(size, *ends, screws)[0] - REAR_CHANNEL_D / 2
        report(f"{size} {label} cover screws to lead", wall >= 0.8,
               f"{wall:.1f} mm (min 0.8)")
        spare = min(tips) - (COVER_PLANE - 7)
        grip = COVER_PLANE - max(tips)
        report(f"{size} {label} cover screw depth",
               spare >= 0.2 and grip >= 3.0,
               f"{grip:.1f} mm grip, {spare:.1f} mm spare")


def _check_floors(size, shapes, report):
    """Thinnest point of each pod floor on a grid."""
    for side, key in ((1, "pod-board"), (-1, "pod-battery")):
        cx, cy = BOARD_CAVITY if side == 1 else BATTERY_CAVITY
        top = POD_FLOOR_TOP if side == 1 else BATTERY_FLOOR_TOP
        plane = _pod_plane(size, side)
        thin = 1e9
        for x in (0.0, 8.0, -8.0, cx / 2 - 3.5, 3.5 - cx / 2):
            for y in (0.0, cy / 2 - 0.5, 0.5 - cy / 2):
                probe = cq.Solid.makeCylinder(0.1, top + 20, V(x, y, -20),
                                              V(0, 0, 1))
                hit = shapes[f"{size}-{key}"].intersect(_local(probe, plane))
                thin = min(thin, hit.Volume() / (math.pi * 0.01))
        report(f"{size} {key} floor", thin >= MIN_WALL,
               f"{thin:.1f} mm (min {MIN_WALL})")


def fit_checks(shapes, overlap, report):
    for size in SIZES:
        front = shapes[f"{size}-front"]
        pb, pc = shapes[f"{size}-pod-board"], shapes[f"{size}-pod-battery"]
        rear = shapes[f"{size}-rear"]
        cb = build_cover(size, 1, "branded").val()
        cc = build_cover(size, -1).val()
        head = frame.build_head(size).val()
        board = build_board_proxy(size).val()
        battery = build_battery_proxy(size).val()
        pills, nano = (p.val() for p in build_variant_b_proxies(size))
        print(f"  size {size}: circumference {SIZES[size]:.0f} mm")
        pairs = {"front/pod-board": (front, pb), "front/pod-battery": (front, pc),
                 "rear/pod-board": (rear, pb), "rear/pod-battery": (rear, pc),
                 "cover-board/pod": (cb, pb), "cover-battery/pod": (cc, pc),
                 "board/pod": (board, pb), "board/cover": (board, cb),
                 "battery/pod": (battery, pc), "battery/cover": (battery, cc),
                 "B nano/pod": (nano, pb), "B nano/cover": (nano, cb),
                 "B pills/pod": (pills, pc), "B pills/cover": (pills, cc)}
        for label, (x, y) in pairs.items():
            v = overlap(x, y)
            report(f"{size} {label} overlap", v <= 0.01, f"{v:.3f} mm3")
        # The board and the battery stay inside the closed pod (pod + cover).
        for label, proxy, pod, cov in (("board", board, pb, cb),
                                       ("battery", battery, pc, cc)):
            raw = _pod_raw(size, 1 if label == "board" else -1)
            outside = proxy.cut(raw).Volume()
            report(f"{size} {label} inside the pod", outside <= 0.01,
                   f"{outside:.3f} mm3 outside")
        g = front.distance(head)
        report(f"{size} front to scalp", g >= 0.3, f"{g:.2f} mm")
        for label, part, lim in (("pod-board", pb, MIN_POD_CLEAR),
                                 ("pod-battery", pc, MIN_POD_CLEAR),
                                 ("rear", rear, MIN_REAR_CLEAR)):
            g = part.distance(head)
            report(f"{size} {label} to scalp", g >= lim,
                   f"{g:.1f} mm (min {lim})")
        zmin = min(pb.BoundingBox().zmin, pc.BoundingBox().zmin)
        print(f"  size {size}: lowest point of the pods z = {zmin:.1f} mm "
              "(ear canal level is about z = 0 on this head model)")
        for key in (f"{size}-front", f"{size}-rear", f"{size}-pod-board"):
            bb = shapes[key].BoundingBox()
            dims = sorted((bb.xlen, bb.ylen, bb.zlen))
            report(f"{key} in {BED:.0f} mm volume", dims[-1] <= BED,
                   " x ".join(f"{d:.0f}" for d in dims) + " mm")
        _check_leads(size, shapes, report)
        _check_floors(size, shapes, report)
        for name in REAR_SITES:
            c, n = frame.hub_frame(size, RING_THETA, ELECTRODES[name])
            tool = frame._cyl(frame.SCREW_HEAD_D, frame.DRIVER_LENGTH,
                              c + _across(n) * (frame.HUB_D / 2 + 1.0),
                              _across(n))
            v = overlap(tool, rear)
            report(f"{size} lock screw {name} access", v <= 0.01,
                   f"{v:.3f} mm3")
            carrier = place_carrier(size, name).val()
            v = overlap(carrier, rear)
            report(f"{size} carrier {name} / rear", v <= 0.01, f"{v:.3f} mm3")
            g = carrier.distance(head)
            report(f"{size} carrier {name} / scalp", g > 0, f"{g:.1f} mm")


# ----------------------------------------------------------------- renders

def assembly(size="M", variant="branded"):
    """Every part in place, for renders: name -> (shape, colour key)."""
    parts = {
        "front": (build_front(size), "pink"),
        "pod_board": (build_pod(size, 1), "glass"),
        "pod_battery": (build_pod(size, -1), "glass"),
        "rear": (build_rear(size), "pink"),
        "cover_board": (build_cover(size, 1, variant), "pink"),
        "cover_battery": (build_cover(size, -1), "pink"),
        "board": (build_board_proxy(size), "board"),
        "battery": (build_battery_proxy(size), "board"),
    }
    for name in REAR_SITES:
        parts[f"carrier_{name}"] = (place_carrier(size, name), "glass")
    return parts


def render_views():
    m = "M"
    parts = assembly(m)
    head = frame.build_head(m)
    items = list(parts.values())
    hero = [(430, 330, 240), (0, 0, 55), (0, 0, 1)]
    back = [(-470, 300, 260), (-20, 0, 50), (0, 0, 1)]
    side = [(30, 520, 120), (0, 0, 40), (0, 0, 1)]
    return [("band-branded.png", items, hero, 1.3),
            ("on-head-front.png", [(head, "head")] + items, hero, 1.15),
            ("on-head-back.png", [(head, "head")] + items, back, 1.15),
            ("on-head-side.png", [(head, "head")] + items, side, 1.2)]
