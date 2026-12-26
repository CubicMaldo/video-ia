"""Icono 3D ortografico de Minecraft a partir de las texturas vanilla del jar local de Prism.

  python tools/mc_iso.py block/tnt -o tnt.png
  python tools/mc_iso.py cow -o cow.png --yaw 40 --pitch 28
  python tools/mc_iso.py chest -o chest_front.png --yaw 0 --pitch 0

  python tools/mc_iso.py structure/trial_chambers/chamber/chamber_4 -o chamber.png --crop 0,0,0,23,10,23
  python tools/mc_iso.py portal_on -o end_portal_active.png

Acepta cualquier modelo de bloque del juego (block/...), cualquier estructura del jar (structure/...),
un estado de bloque (state/red_bed[facing=north,part=head]) y los presets cow, chest, iron_golem, warden, bed, portal_off y portal_on.
--crop x1,y1,z1,x2,y2,z2 conserva solo esa caja de bloques, para abrir muros y techo.
"""
import argparse, functools, glob, gzip, io, json, os, struct, zipfile
import numpy as np
from PIL import Image

COW = ("entity/cow/cow_temperate", [
    ((0, 0), (-4, -4, -6, 8, 8, 6), (0, 4, -8), 0), ((1, 33), (-3, 1, -7, 6, 3, 1), (0, 4, -8), 0),
    ((22, 0), (-5, -5, -5, 1, 3, 1), (0, 4, -8), 0), ((22, 0), (4, -5, -5, 1, 3, 1), (0, 4, -8), 0),
    ((18, 4), (-6, -10, -7, 12, 18, 10), (0, 5, 2), 90),
    *[((0, 16), (-2, 0, -2, 4, 12, 4), (x, 12, z), 0) for x in (-4, 4) for z in (-6, 7)]])
CHEST = ("entity/chest/normal", [
    ((0, 19), (1, 0, 1, 14, 10, 14), (0, 0, 0), 180), ((0, 0), (1, 0, 0, 14, 5, 14), (0, -9, -1), 180),
    ((0, 0), (7, -2, 14, 2, 4, 1), (0, -9, -1), 180)])
GOLEM = ("entity/iron_golem/iron_golem", [
    ((0, 0), (-4, -12, -5.5, 8, 10, 8), (0, -7, -2), 0), ((24, 0), (-1, -5, -7.5, 2, 4, 2), (0, -7, -2), 0),
    ((0, 40), (-9, -2, -6, 18, 12, 11), (0, -7, 0), 0), ((0, 70), (-4.5, 10, -3, 9, 5, 6), (0, -7, 0), 0),
    ((60, 21), (-13, -2.5, -3, 4, 30, 6), (0, -7, 0), 0), ((60, 58), (9, -2.5, -3, 4, 30, 6), (0, -7, 0), 0),
    ((37, 0), (-3.5, -3, -3, 6, 16, 5), (-4, 11, 0), 0), ((60, 0), (-3.5, -3, -3, 6, 16, 5), (5, 11, 0), 0)])
WARDEN = ("entity/warden/warden", [
    ((0, 0), (-9, -13, -4, 18, 21, 11), (0, 3, 0), 0), ((0, 32), (-8, -16, -5, 16, 16, 10), (0, -10, 0), 0),
    ((90, 11), (-2, -11, -4.1, 9, 21, 0), (-7, 1, 0), 0), ((90, 11), (-7, -11, -4.1, 9, 21, 0), (7, 1, 0), 0),
    ((52, 32), (-16, -13, 0, 16, 16, 0), (-8, -22, 0), 0), ((58, 0), (0, -13, 0, 16, 16, 0), (8, -22, 0), 0),
    ((44, 50), (-4, 0, -4, 8, 28, 8), (-13, -10, 1), 0), ((0, 58), (-4, 0, -4, 8, 28, 8), (13, -10, 1), 0),
    ((76, 48), (-3.1, 0, -3, 6, 13, 6), (-5.9, 11, 0), 0), ((76, 76), (-2.9, 0, -3, 6, 13, 6), (5.9, 11, 0), 0)])
ENTITIES = {"cow": COW, "chest": CHEST, "iron_golem": GOLEM, "warden": WARDEN}


GRASS_TINT = np.array([124, 189, 107, 255]) / 255
SIDES = {"west": (-1, 0, 0), "east": (1, 0, 0), "down": (0, -1, 0), "up": (0, 1, 0), "north": (0, 0, -1), "south": (0, 0, 1)}
FLIP = np.diag([1.0, -1.0, -1.0])


@functools.lru_cache(None)
def client_jar():
    jars = glob.glob(os.path.join(os.environ["APPDATA"], "PrismLauncher/libraries/com/mojang/minecraft/*/minecraft-*-client.jar"))
    jar = max(jars, key=lambda p: [int(n) for n in os.path.basename(os.path.dirname(p)).split(".") if n.isdigit()])
    return zipfile.ZipFile(jar)


@functools.lru_cache(None)
def read(path, root="assets/minecraft/"):
    return client_jar().read(root + path)


@functools.lru_cache(None)
def load(name):
    return np.asarray(Image.open(io.BytesIO(read(f"textures/{name}.png"))).convert("RGBA"), float)


def nbt(buf):
    pos = 0

    def num(fmt):
        nonlocal pos
        v = struct.unpack_from(">" + fmt, buf, pos)[0]
        pos += struct.calcsize(">" + fmt)
        return v

    def text():
        nonlocal pos
        n = num("H")
        pos += n
        return buf[pos - n:pos].decode("utf8", "replace")

    def value(tag):
        if tag <= 6:
            return num("bhiqfd"[tag - 1])
        if tag == 8:
            return text()
        if tag == 9:
            kind = num("b")
            return [value(kind) for _ in range(num("i"))]
        if tag == 10:
            out = {}
            while kind := num("b"):
                key = text()
                out[key] = value(kind)
            return out
        return [num({7: "b", 11: "i", 12: "q"}[tag]) for _ in range(num("i"))]

    num("b")
    text()
    return value(10)


def parse_state(text):
    name, _, props = text.rstrip("]").partition("[")
    return name.split(":")[-1], dict(p.split("=") for p in props.split(",") if p)


def matches(cond, props):
    if "OR" in cond or "AND" in cond:
        return (any if "OR" in cond else all)(matches(c, props) for c in cond.get("OR", cond.get("AND")))
    return all(props.get(k) in str(v).split("|") for k, v in cond.items())


def state_models(name, props):
    d = json.loads(read(f"blockstates/{name}.json"))
    if "variants" in d:
        picks = [v for k, v in d["variants"].items() if matches(dict(p.split("=") for p in k.split(",") if p), props)][:1]
    else:
        picks = [p["apply"] for p in d["multipart"] if matches(p.get("when", {}), props)]
    for m in picks:
        m = m[0] if isinstance(m, list) else m
        yield m["model"], rot("y", -m.get("y", 0)) @ rot("x", -m.get("x", 0))


@functools.lru_cache(None)
def is_cube(name):
    m = json.loads(read(f"models/{name.split(':')[-1]}.json"))
    if "elements" in m:
        e = m["elements"]
        return len(e) == 1 and e[0]["from"] == [0, 0, 0] and e[0]["to"] == [16, 16, 16]
    return "parent" in m and is_cube(m["parent"])


def scene_quads(blocks):
    placed = {at: list(state_models(*state)) for at, state in blocks.items()}
    solid = {at for at, models in placed.items() if models and is_cube(models[0][0])
             and not any(k in blocks[at][0] for k in ("grate", "glass", "leaves"))}
    for at, models in placed.items():
        near = {d for d in SIDES.values() if tuple(np.add(at, d)) in solid}
        for model, turn in models:
            hidden = {s for s, d in SIDES.items() if tuple(np.rint(turn @ d).astype(int)) in near}
            for o, eu, ev, t in model_quads(model, hidden):
                w = turn @ (FLIP @ o - 8) + 8 + np.multiply(at, 16)
                yield FLIP @ w, FLIP @ turn @ FLIP @ eu, FLIP @ turn @ FLIP @ ev, t


def structure(name, crop):
    d = nbt(gzip.decompress(read(name + ".nbt", "data/minecraft/")))
    blocks = {}
    for b in d["blocks"]:
        p = d["palette"][b["state"]]
        state = p.get("id", p.get("Name")).split(":")[-1], p.get("properties", p.get("Properties", {}))
        if state[0] == "jigsaw":
            state = parse_state(b["nbt"]["final_state"])
        if "air" in state[0] or state[0] == "structure_void":
            continue
        if not crop or all(crop[i] <= b["pos"][i] <= crop[i + 3] for i in range(3)):
            blocks[tuple(b["pos"])] = state
    return blocks


def portal(active):
    frames = [((x, 0, z), f) for k in (1, 2, 3) for x, z, f in ((k, 0, "south"), (k, 4, "north"), (0, k, "east"), (4, k, "west"))]
    eyes = {(1, 0, 0), (3, 0, 0), (0, 0, 3)}
    yield from scene_quads({at: ("end_portal_frame", {"facing": f, "eye": str(active or at in eyes).lower()}) for at, f in frames})
    if active:
        sky = np.tile(load("environment/end_sky"), (2, 2, 1))[..., :3] / 255
        stars = load("entity/end_portal/end_portal")[:128, :128, :3].repeat(2, 0).repeat(2, 1) / 255
        rgb = sky * (0.022, 0.098, 0.11)
        for i, tint in enumerate([(0.012, 0.09, 0.099), (0.028, 0.09, 0.1), (0.047, 0.11, 0.1), (0.1, 0.18, 0.19), (0.18, 0.31, 0.34)]):
            rgb = rgb + np.roll(np.rot90(stars, i), 37 * i, (0, 1)) * np.multiply(tint, 1.7)
        t = np.dstack([(rgb * 255).clip(0, 255), np.full((256, 256), 255.0)])
        yield FLIP @ np.array([16.0, 12.0, 16.0]), FLIP @ np.array([48.0, 0, 0]), FLIP @ np.array([0, 0, 48.0]), t


def model_quads(name, hidden=()):
    textures, elements = {}, None
    while name:
        m = json.loads(read(f"models/{name.split(':')[-1]}.json"))
        textures = {**m.get("textures", {}), **textures}
        elements = elements or m.get("elements")
        name = m.get("parent")
    e = np.eye(3)
    for el in elements or []:
        (x1, y1, z1), (x2, y2, z2) = el["from"], el["to"]
        w, h, d = (x2 - x1) * e[0], (y2 - y1) * e[1], (z2 - z1) * e[2]
        sides = {"north": ((x2, y2, z1), -w, -h, (16 - x2, 16 - y2, 16 - x1, 16 - y1)),
                 "south": ((x1, y2, z2), w, -h, (x1, 16 - y2, x2, 16 - y1)),
                 "west": ((x1, y2, z1), d, -h, (z1, 16 - y2, z2, 16 - y1)),
                 "east": ((x2, y2, z2), -d, -h, (16 - z2, 16 - y2, 16 - z1, 16 - y1)),
                 "up": ((x1, y2, z1), w, d, (x1, z1, x2, z2)),
                 "down": ((x1, y1, z2), w, -d, (x1, 16 - z2, x2, 16 - z1))}
        spin = el.get("rotation")
        r = rot(spin["axis"], spin["angle"]) if spin and "axis" in spin and spin["axis"] != "z" else np.eye(3)
        pivot = np.array(spin["origin"] if spin else (0, 0, 0), float)
        for side, face in el["faces"].items():
            if face.get("cullface") in hidden:
                continue
            ref = face["texture"]
            while ref in textures or ref.startswith("#"):
                ref = textures[ref.lstrip("#")]
                ref = ref["sprite"] if isinstance(ref, dict) else ref
            ref = ref.split(":")[-1]
            tex = load(ref)
            n = tex.shape[1]
            o, eu, ev, uv = sides[side]
            u1, v1, u2, v2 = (round(c * n / 16) for c in face.get("uv", uv))
            t = tex[min(v1, v2):max(v1, v2), min(u1, u2):max(u1, u2)]
            t = t[::-1 if v2 < v1 else 1, ::-1 if u2 < u1 else 1]
            t = np.rot90(t, -face.get("rotation", 0) // 90)
            if "tintindex" in face and ("grass" in ref or "fern" in ref):
                t = t * GRASS_TINT
            if t.size:
                yield FLIP @ (r @ (np.array(o, float) - pivot) + pivot), FLIP @ r @ eu, FLIP @ r @ ev, t


def faces(box, tex, uv):
    x, y, z, w, h, d = box
    e = np.eye(3)
    f = {"right": ((x, y, z + d), -d * e[2], h * e[1], (0, d, d, h)),
         "front": ((x, y, z), w * e[0], h * e[1], (d, d, w, h)),
         "left": ((x + w, y, z), d * e[2], h * e[1], (d + w, d, d, h)),
         "back": ((x + w, y, z + d), -w * e[0], h * e[1], (2 * d + w, d, w, h)),
         "top": ((x, y, z + d), w * e[0], -d * e[2], (d, 0, w, d)),
         "bottom": ((x, y + h, z), w * e[0], d * e[2], (d + w, 0, w, d))}
    for side, (o, eu, ev, (u, v, uw, vh)) in f.items():
        t = tex[uv[1] + v:uv[1] + v + vh, uv[0] + u:uv[0] + u + uw]
        if not t.size:
            continue
        yield np.array(o, float), eu, ev, t[::-1] if side == "bottom" else t


def rot(axis, deg):
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]] if axis == "x" else [[c, 0, s], [0, 1, 0], [-s, 0, c]])


def render(quads, yaw, pitch, size):
    view = rot("x", pitch) @ rot("y", yaw)
    ss = size * 2
    q = []
    for o, eu, ev, t in quads:
        n = np.cross(eu, ev)
        n /= np.linalg.norm(n)
        if (view @ n)[2] < -1e-9:
            continue
        shade = 1.0 if abs(n[1]) > 0.7 else 0.8 if abs(n[2]) > 0.7 else 0.62
        q.append((view @ o, view @ eu, view @ ev, t, shade))
    pts = np.array([o + a * eu + b * ev for o, eu, ev, _, _ in q for a in (0, 1) for b in (0, 1)])[:, :2]
    lo, hi = pts.min(0), pts.max(0)
    k = ss * 0.98 / (hi - lo).max()
    off = ss / 2 - k * (lo + hi) / 2
    img, zbuf = np.zeros((ss, ss, 4)), np.full((ss, ss), np.inf)
    for o, eu, ev, t, shade in q:
        m = k * np.array([eu[:2], ev[:2]]).T
        if abs(np.linalg.det(m)) < 1e-6:
            continue
        inv = np.linalg.inv(m)
        corner = k * o[:2] + off
        quad = np.array([corner, corner + m[:, 0], corner + m[:, 1], corner + m.sum(1)])
        (x0, y0), (x1, y1) = np.floor(quad.min(0)).astype(int).clip(0), np.ceil(quad.max(0)).astype(int) + 1
        yy, xx = np.mgrid[y0:min(y1, ss), x0:min(x1, ss)] + 0.5
        part, zpart = img[y0:y1, x0:x1], zbuf[y0:y1, x0:x1]
        px, py = xx - corner[0], yy - corner[1]
        a, b = inv[0, 0] * px + inv[0, 1] * py, inv[1, 0] * px + inv[1, 1] * py
        depth = o[2] + a * eu[2] + b * ev[2]
        ok = (a >= 0) & (a < 1) & (b >= 0) & (b < 1) & (depth < zpart)
        tx = t[(b[ok] * t.shape[0]).astype(int), (a[ok] * t.shape[1]).astype(int)].copy()
        tx[:, :3] *= shade
        solid = tx[:, 3] > 0
        r, c = np.nonzero(ok)
        part[r[solid], c[solid]], zpart[r[solid], c[solid]] = tx[solid], depth[ok][solid]
    return Image.fromarray(img.clip(0, 255).astype("uint8")).resize((size, size), Image.Resampling.BOX)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("model")
    p.add_argument("-o", "--out", required=True)
    p.add_argument("--yaw", type=float, default=45)
    p.add_argument("--pitch", type=float, default=30)
    p.add_argument("--size", type=int, default=512)
    p.add_argument("--crop", type=lambda s: [int(n) for n in s.split(",")])
    a = p.parse_args()
    if a.model in ENTITIES:
        name, parts = ENTITIES[a.model]
        tex, quads = load(name).copy(), []
        if a.model == "warden":
            heart = load("entity/warden/warden_heart")
            glow = heart[..., 3:] / 255
            tex[..., :3] = tex[..., :3] * (1 - glow) + heart[..., :3] * glow
        for uv, box, pos, deg in parts:
            r = rot("x", deg)
            quads += [(r @ o + pos, r @ eu, r @ ev, t) for o, eu, ev, t in faces(box, tex, uv)]
    elif a.model.startswith("portal_"):
        quads = list(portal(a.model == "portal_on"))
    elif a.model == "bed":
        quads = list(scene_quads({(0, 0, z): ("red_bed", {"facing": "north", "part": p}) for z, p in enumerate(("head", "foot"))}))
    elif a.model.startswith("state/"):
        quads = list(scene_quads({(0, 0, 0): parse_state(a.model[6:])}))
    elif a.model.startswith("structure/"):
        quads = list(scene_quads(structure(a.model, a.crop)))
    else:
        quads = list(model_quads(a.model))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    out = render(quads, a.yaw, a.pitch, a.size)
    assert out.getbbox(), "render vacio"
    out.save(a.out)


if __name__ == "__main__":
    main()
