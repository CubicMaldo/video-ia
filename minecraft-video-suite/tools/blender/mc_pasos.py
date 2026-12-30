"""Pisadas de verdad para un Char "player" ya animado con actua: cada pie se queda clavado donde pisa y solo se mueve levantado.

    actua(p, claves, cadencia)
    clava(p, 1471, 1649, [("Left", 1493, 1496), ("Right", 1496, 1499), ...])     pie, cuadro en que despega, cuadro en que pisa; piso = altura del suelo
    bota(p, 1649, 1657, .2)                                                       salto con caída de verdad: altura .2 entre esos cuadros

La cadera, el torso y los brazos no cambian; las piernas se recalculan rígidas hacia su pie. Cada pie pisa bajo la cadera del momento
central de su apoyo, así que basta con decir cuándo; al inclinarse la pierna apoya el canto de la suela en vez de hundirla. Prueba: python tools/blender/mc_pasos.py
"""
import math

ABRE, SUELA = .06, .11


def _pie(pasos, f, fin, bajo, alza=.07):
    """Dónde está el pie en el cuadro f. pasos = [(despega, pisa), ...] de ese pie; bajo(f) = (x, y) neutro bajo la cadera; el primero (a, a) es dónde empieza."""
    (_, sitio), z = pasos[0], 0
    sitio = bajo(sitio)
    for i, (u, v) in enumerate(pasos[1:], 1):
        if f <= u:
            break
        va = bajo((v + (pasos[i + 1][0] if i + 1 < len(pasos) else fin)) / 2)
        s = min(1, (f - u) / (v - u))
        t = s * s * (3 - 2 * s)
        sitio, z = tuple(a + (b - a) * t for a, b in zip(sitio, va)), alza * math.sin(math.pi * s)
    return (*sitio, z)


def _curvas(p):
    return {(c.data_path, c.array_index): {round(k.co.x): k for k in c.keyframe_points} for c in p.root.animation_data.action.fcurves}


def clava(p, a, b, pasos, piso=0):
    from mathutils import Euler, Matrix, Vector
    c, A, hueso = _curvas(p), p.arm.matrix_parent_inverse @ p.arm.matrix_basis, p.arm.data.bones
    lee = lambda via, f: [c[via, i][f].co.y for i in range(3)]
    raiz = lambda f: Matrix.Translation(lee("location", f)) @ Euler(lee("rotation_euler", f)).to_matrix().to_4x4() @ Matrix.Scale(p.root.scale.x, 4)
    M = {f: raiz(f) for f in range(a, b + 1)}
    for lado, s in (("Left", 1), ("Right", -1)):
        cadera, planta = A @ hueso[f"Leg:{lado}:Upper"].head_local, A @ hueso[f"Leg:{lado}:Lower"].tail_local
        largo, suelo = planta - cadera, piso + planta.z * p.root.scale.x

        def bajo(f):
            f = round(f)
            h, t = M[f] @ cadera, c["rotation_euler", 2][f].co.y
            return h.x + s * ABRE * math.cos(t), h.y + s * ABRE * math.sin(t)
        mios = [(a, a)] + sorted((u, v) for l, u, v in pasos if l == lado)
        for f in range(a, b + 1):
            x, y, z = _pie(mios, f, b, bajo)
            hacia = lambda alto: M[f].inverted() @ Vector((x, y, alto)) - cadera
            v = hacia(suelo + z)
            v = hacia(suelo + z + SUELA * math.sin((M[f].to_3x3() @ v).angle(Vector((0, 0, -1)))))
            q = largo.rotation_difference(v)
            p._bone(f, f"Leg:{lado}:Upper", (*(math.degrees(r) for r in q.to_euler("XYZ")), *(v - q @ largo)))
    return p


def bota(p, a, b, h):
    z = _curvas(p)["location", 2]
    z0, z1 = z[a].co.y, z[b].co.y
    for f in range(a, b + 1):
        t = (f - a) / (b - a)
        z[f].co.y = z0 + (z1 - z0) * t + 4 * h * t * (1 - t)
    return p


def _prueba():
    anda = lambda f: (0, -.03 * f)
    pasos = [(0, 0), (10, 16), (24, 30)]
    q = [_pie(pasos, f, 40, anda) for f in range(41)]
    assert len({q[f] for f in range(11)}) == 1 and len({q[f][:2] for f in range(16, 25)}) == 1, "el pie apoyado se mueve"
    assert q[13][2] > .06 and q[16][2] < 1e-9, "el pie no se levanta o no vuelve al suelo"
    assert abs(q[20][1] - anda(20)[1]) < 1e-9, "no pisa bajo el centro de su apoyo"
    print("mc_pasos: bien")


if __name__ == "__main__":
    _prueba()
