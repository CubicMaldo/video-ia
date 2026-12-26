"""Fluidez para un personaje de piezas rígidas: de unas poses clave saca un dibujo por cuadro con solape, asentado, pasos y respiración.

    actua(p, claves, cadencia)                 claves y cadencia como las de Char.play; una clave más: lado = grados que el torso se inclina hacia su izquierda sin mover los pies
    actua(..., exacto=[(a, b)])                 en esos cuadros manda la pose clave sin añadidos: contactos de la mano, bloque en su hueco
    actua(..., aire=[(a, b, 0)])                respiración multiplicada en ese tramo: 0 = congelado a propósito, 2 = jadeo
    actua(..., pausa=[(a, b)])                  esos cuadros van a un dibujo cada dos aunque haya movimiento

La cabeza se adelanta al torso y baja al girar; el torso se pasa un poco y se asienta; los brazos llegan tarde y se abren al girar o caer.
De pie, las piernas se abren en A y la cabeza se ladea al mirar a un lado, como en los tráileres del juego.
La cadera y los pies siguen las claves: el torso oscila sobre ellos. Si gira o se corre sin mover las piernas, da pasos; al parar,
la pierna de atrás se junta primero y la de delante después, cada una levantada del suelo.
Cadencia: un dibujo por cuadro donde hay gesto, la de `cadencia` en las esperas.
Prueba: python tools/blender/mc_vivo.py
"""
import math

PIERNA = .7
ABRE = 5
ANGULOS = ("head", "al", "ar", "ll", "lr")


def _arriba(rz, pitch, lado=0):
    t, p, q = math.radians(rz), math.radians(pitch), math.radians(lado)
    x, y = math.cos(p) * math.sin(q), -math.sin(p)
    return math.cos(t) * x - math.sin(t) * y, math.sin(t) * x + math.cos(t) * y, math.cos(p) * math.cos(q)


def _canales(claves):
    """Claves con su herencia, por canal. La raíz pasa a ser la cadera y las piernas se miden contra el suelo, para que los pies no resbalen entre dos poses."""
    cur, out = dict(loc=(0, 0, 0), rz=0, pitch=0, lado=0), {}
    for f, k in claves:
        cur.update(k)
        u = _arriba(cur["rz"], cur["pitch"])
        c = {f"cadera{i}": cur["loc"][i] + PIERNA * u[i] for i in range(3)}
        c.update(rz=cur["rz"], pitch=cur["pitch"], lado=cur["lado"])
        for n in ANGULOS:
            v = tuple(cur.get(n, ())) + (0,) * 6
            c.update({f"{n}{i}": v[i] for i in range(6)})
        c["ll0"] += cur["pitch"]
        c["lr0"] += cur["pitch"]
        out[f] = c
    fs = sorted(out)
    return fs, {n: [out[f][n] for f in fs] for n in out[fs[0]]}


def _curva(fs, v):
    """Un valor por cuadro: pasa por las claves sin salirse de ellas y sin frenar en las intermedias."""
    n = len(fs)
    if n == 1:
        return [v[0]]
    h = [b - a for a, b in zip(fs, fs[1:])]
    d = [(b - a) / q for a, b, q in zip(v, v[1:], h)]
    m = [0] + [0 if a * b <= 0 else (p + q) * 3 / ((2 * q + p) / a + (q + 2 * p) / b) for a, b, p, q in zip(d, d[1:], h, h[1:])] + [0]
    out = []
    for i in range(n - 1):
        for k in range(h[i]):
            t = k / h[i]
            out.append(v[i] * (1 + 2 * t) * (1 - t) ** 2 + m[i] * h[i] * t * (1 - t) ** 2 + v[i + 1] * t * t * (3 - 2 * t) + m[i + 1] * h[i] * t * t * (t - 1))
    return out + [v[-1]]


def _muelle(x, hz, freno, fps=30, pasos=8):
    """Sigue a x con inercia: llega tarde, se pasa un poco y se asienta."""
    w, dt, y, v, out = math.tau * hz, 1 / fps / pasos, x[0], 0, [x[0]]
    for a, b in zip(x, x[1:]):
        for k in range(1, pasos + 1):
            v += (w * w * (a + (b - a) * k / pasos - y) - 2 * freno * w * v) * dt
            y += v * dt
        out.append(y)
    return out


def _vel(x):
    n = len(x)
    return [(x[min(n - 1, i + 1)] - x[max(0, i - 1)]) / 2 for i in range(n)]


def _media(x, r):
    return [sum(q) / len(q) for i in range(len(x)) for q in [x[max(0, i - r):i + r + 1]]]


def _tope(x, m):
    return max(-m, min(m, x))


def _peso(f0, n, tramos, borde):
    """1 dentro de los tramos, con entrada y salida de `borde` cuadros."""
    out = [0] * n
    for a, b in tramos:
        for i in range(n):
            out[i] = max(out[i], min(1, max(0, 1 - max(a - f0 - i, f0 + i - b, 0) / borde)))
    return out


def _frena(fs, clave, B, quieto=.16, alza=.07):
    """Cierra la zancada en dos pasos: retrasa en B la pierna adelantada y devuelve cuánto sube cada pie."""
    f0, sube = fs[0], {l: [0] * len(B["ll0"]) for l in ("ll", "lr")}
    for i in range(1, len(fs) - 1):
        a, b, c = fs[i - 1:i + 2]
        x = {l: clave[f"{l}0"][i - 1:i + 2] for l in ("ll", "lr")}
        cierra = abs(x["ll"][0] - x["lr"][0]) - abs(x["ll"][1] - x["lr"][1])
        espera = max(abs(x[l][2] - x[l][1]) for l in x) < 6
        if b - a > 8 or c - b < 3 or cierra < 20 or not espera or min(abs(x[l][1] - x[l][0]) for l in x) < 8 or math.dist(*([clave[f"cadera{j}"][k] for j in range(3)] for k in (i - 1, i))) > quieto:
            continue
        d, delante = min(3, b - a), min(x, key=lambda l: x[l][0])
        q = B[f"{delante}0"]
        q[a - f0:b + d - f0] = [q[max(a, f - d) - f0] for f in range(a, b + d)]
        for l, r in ((delante, d), ("lr" if delante == "ll" else "ll", 0)):
            for f in range(a + r, b + r):
                sube[l][f - f0] = alza * math.sin(math.pi * (f - a - r) / (b - a))
    return sube


def vivo(claves, cad, exacto=(), aire=(), pausa=()):
    fs, clave = _canales(claves)
    f0, n = fs[0], fs[-1] - fs[0] + 1
    B = {k: _curva(fs, v) for k, v in clave.items()}
    sube = _frena(fs, clave, B)
    V = {k: _vel(v) for k, v in B.items()}
    R = range(n)
    luego = lambda x, d: [x[min(n - 1, i + d)] for i in R]
    de_pie = [math.cos(math.radians(_tope(p, 90))) ** 4 for p in B["pitch"]]

    gesto = [max(abs(V[c][i]) for c in ("rz", "pitch", "lado", "head0", "head2", "al0", "al1", "ar0", "ar1", "ll0", "lr0")) + 90 * math.hypot(*(V[f"cadera{j}"][i] for j in range(3))) for i in R]
    calma = _media([1 - min(1, g / 2.5) for g in gesto], 5)
    soplo = [1] * n
    for a, b, m in aire:
        soplo = [s + (m - s) * w for s, w in zip(soplo, _peso(f0, n, [(a, b)], 6))]
    calma = [c * s for c, s in zip(calma, soplo)]
    onda = lambda i, T, fase=0: math.sin(math.tau * (f0 + i) / T + fase)

    ade = [_tope(math.sin(math.radians(r)) * a - math.cos(math.radians(r)) * b, .05) for r, a, b in zip(B["rz"], _vel(V["cadera0"]), _vel(V["cadera1"]))]
    suelo = [(abs(p) < 55) * (1 - min(1, abs(v) / .03)) for p, v in zip(B["pitch"], V["cadera2"])]
    empuje = [_tope(230 * a, 7) * s for a, s in zip(_media(ade, 2), suelo)]
    torso = [a + b for a, b in zip(_muelle([p + e for p, e in zip(B["pitch"], empuje)], 4.6, .55), [1.1 * c * onda(i, 66) for i, c in enumerate(calma)])]

    giro = [abs(v) * w for v, w in zip(luego(V["rz"], 2), de_pie)]
    cab_x = _muelle(luego([p * w + h for p, h, w in zip(B["pitch"], B["head0"], de_pie)], 2), 5, .62)
    cab_z = _muelle(luego([r * w + h for r, h, w in zip(B["rz"], B["head2"], de_pie)], 3), 5, .62)
    gira_cabeza = _media([abs(v) for v in _vel(cab_z)], 1)
    out = {k: list(v) for k, v in B.items()}
    out["pitch"] = torso
    out["head0"] = [cab_x[i] - torso[i] * de_pie[i] + min(8, .9 * gira_cabeza[i]) + calma[i] * .9 * onda(i, 66, -.9) for i in R]
    out["head2"] = [cab_z[i] - B["rz"][i] * de_pie[i] + calma[i] * 1.6 * onda(i, 118, .7) for i in R]
    out["head1"] = _muelle([h + _tope(.16 * z, 7) * w + 2 * c * onda(i, 164) for i, (h, z, w, c) in enumerate(zip(B["head1"], B["head2"], de_pie, calma))], 5, .62)
    out["lado"] = _muelle(B["lado"], 3.6, .55)

    cae = [min(16, max(0, -v) * 60) for v in V["cadera2"]]
    for lado, s, fase in (("al", -1, 0), ("ar", 1, .5)):
        out[f"{lado}0"] = [a - t * w + c * 1.8 * onda(i, 66, -1.3 - fase) for i, (a, t, w, c) in enumerate(zip(_muelle([x + p * w for x, p, w in zip(B[f"{lado}0"], B["pitch"], de_pie)], 4.2, .48), torso, de_pie, calma))]
        out[f"{lado}1"] = [a + s * c * 1.8 * (1 + onda(i, 66, -.6)) for i, (a, c) in enumerate(zip(_muelle([x + s * (min(14, .7 * g) + q) for x, g, q in zip(B[f"{lado}1"], giro, cae)], 4.2, .48), calma))]
        out[f"{lado}2"] = _muelle(B[f"{lado}2"], 4.2, .48)

    corre = [math.hypot(a, b) for a, b in zip(V["cadera0"], V["cadera1"])]
    for l, s in (("ll", -1), ("lr", 1)):
        sin_mover = max(abs(x) for j in (3, 4, 5) for x in B[f"{l}{j}"]) < 1e-6
        for i in R:
            m = ABRE * sin_mover * de_pie[i] * max(0, math.cos(math.radians(B[f"{l}0"][i]))) * (1 - min(1, corre[i] / .08))
            out[f"{l}1"][i] = s * max(s * out[f"{l}1"][i], m) - out["lado"][i]
    B.update(ll1=out["ll1"], lr1=out["lr1"], head1=out["head1"], lado=out["lado"])

    quietas = [max(0, 1 - (abs(V["ll0"][i]) + abs(V["lr0"][i])) / 3) * max(0, 1 - (abs(B["ll0"][i]) + abs(B["lr0"][i])) / 40) * suelo[i] for i in R]
    paso = _media([w * min(1, abs(g) / 5 + c / .035) for w, g, c in zip(quietas, V["rz"], corre)], 2)
    fase = 0
    for i in R:
        fase += math.pi * (abs(V["rz"][i]) / 48 + corre[i] / .34)
        out["ll0"][i] += 15 * paso[i] * math.sin(fase)
        out["lr0"][i] -= 15 * paso[i] * math.sin(fase)
        out["cadera2"][i] += .03 * paso[i] * math.sin(fase) ** 2

    for l in sube:
        out[f"{l}5"] = [a + b for a, b in zip(out[f"{l}5"], sube[l])]

    fijo = _peso(f0, n, exacto, 4)
    for k, x in out.items():
        out[k] = [a + (b - a) * w for a, b, w in zip(x, B[k], fijo)]
    res = []
    for i in R:
        g = {k: x[i] for k, x in out.items()}
        u = _arriba(g["rz"], g["pitch"], g["lado"])
        k = dict(loc=tuple(g[f"cadera{j}"] - PIERNA * u[j] for j in range(3)), rz=g["rz"], pitch=g["pitch"], lado=g["lado"])
        g["ll0"] -= g["pitch"]
        g["lr0"] -= g["pitch"]
        k.update({a: tuple(g[f"{a}{j}"] for j in range(6)) for a in ANGULOS})
        res.append((f0 + i, k))
    return res, _cadencia(cad, f0, [g > 2.2 for g in gesto], pausa)


def actua(p, *a, **k):
    """Char.play con las claves de `vivo`; la inclinación lateral va al eje de la raíz que play deja libre."""
    claves, cad = vivo(*a, **k)
    p.play([(f, {n: v for n, v in q.items() if n != "lado"}) for f, q in claves], cad)
    giro = next(c for c in p.root.animation_data.action.fcurves if c.data_path == "rotation_euler" and c.array_index == 1)
    for punto, (f, q) in zip(giro.keyframe_points, claves):
        assert round(punto.co.x) == f, (punto.co.x, f)
        punto.co.y = math.radians(q["lado"])
        punto.interpolation = "LINEAR"
    giro.update()
    return p


def _cadencia(cad, f0, gesto, pausa):
    """La cadencia pedida, con un dibujo por cuadro donde hay gesto y en los 6 cuadros en que se asienta. Los tramos de menos de 6 cuadros se unen al vecino."""
    n = len(gesto)
    vivo_ = [any(gesto[max(0, i - 6):i + 3]) for i in range(n)]
    paso = []
    for i in range(n):
        f = f0 + i
        h = next((h for a, b, h in cad if a <= f < b), 2)
        paso.append(2 if h < 2 and any(a <= f < b for a, b in pausa) else h if h != 2 or not vivo_[i] or any(a <= f < b for a, b in pausa) else 1)
    tramos = []
    for i, h in enumerate(paso):
        if tramos and (tramos[-1][2] == h or f0 + i - tramos[-1][0] < 6):
            tramos[-1][1] = f0 + i + 1
        else:
            tramos.append([f0 + i, f0 + i + 1, h])
    return [tuple(t) for t in tramos]


def _prueba():
    dobla = lambda g: dict(loc=(0, PIERNA * math.sin(math.radians(g)), PIERNA * (1 - math.cos(math.radians(g)))), pitch=g, ll=(-g, 0, 0), lr=(-g, 0, 0))
    claves = [(1, dict(dobla(0), rz=0, al=(0, -5, 0), ar=(0, 5, 0), head=(0, 0, 0))), (10, {}), (16, dict(dobla(40), ar=(-90, 5, 0))), (60, {}), (68, dict(rz=90)), (100, {})]
    k, cad = vivo(claves, [(1, 101, 2)], exacto=[(40, 50)])
    k = dict(k)
    pie = lambda q: tuple(c + PIERNA * a - PIERNA * b for c, a, b in zip(q["loc"], _arriba(q["rz"], q["pitch"]), _arriba(q["rz"], q["pitch"] + q["ll"][0])))
    assert max(math.dist(pie(k[f]), (0, 0, 0)) for f in range(1, 58)) < 1e-6, "los pies resbalan al agacharse"
    assert all(abs(k[f]["ar"][0] + 90) < 1e-6 and abs(k[f]["pitch"] - 40) < 1e-6 for f in range(40, 51)), "la ventana exacta no respeta la clave"
    assert max(k[f]["pitch"] for f in range(14, 26)) > 40.8, "el torso no se asienta"
    assert k[30]["al"] != k[36]["al"], "la espera está congelada"
    assert max(abs(k[f]["ll"][0] + k[f]["pitch"]) for f in range(60, 70)) > 6, "gira sin dar pasos"
    assert abs(k[64]["head"][2]) > 5, "la cabeza no se adelanta al giro"
    k = dict(vivo([(1, dict(rz=0, lado=0)), (10, dict(lado=10)), (30, {})], [(1, 31, 2)])[0])
    planta = lambda q: tuple(c + PIERNA * a - PIERNA * b for c, a, b in zip(q["loc"], _arriba(0, 0, q["lado"]), _arriba(0, 0, q["lado"] + (q["ll"][1] + q["lr"][1]) / 2)))
    assert max(math.dist(planta(q), (0, 0, 0)) for q in k.values()) < .02 and k[30]["lado"] > 9, "los pies resbalan al ladearse"
    assert k[30]["ll"][1] + k[30]["lado"] < -ABRE + .1 and k[30]["lr"][1] + k[30]["lado"] > ABRE - .1, "las piernas no se abren"
    zancada = [(1, dict(rz=0, ll=(-24, 0, 0), lr=(24, 0, 0))), (8, {}), (12, dict(ll=(0, 0, 0), lr=(0, 0, 0))), (30, {})]
    q = [k for _, k in vivo(zancada, [(1, 31, 2)])[0]]
    arrastra = lambda l: [abs(b[l][0] - a[l][0]) > 1 and max(a[l][5], b[l][5]) < .02 for a, b in zip(q, q[1:])]
    assert not any(x and y for x, y in zip(arrastra("ll"), arrastra("lr"))) and max(k["lr"][5] for k in q) > .05, "los dos pies se arrastran al parar"
    assert cad[0][2] == 2 and any(h == 1 for *_, h in cad) and all(a[1] == b[0] for a, b in zip(cad, cad[1:])), cad
    print("mc_vivo: bien", cad)


if __name__ == "__main__":
    _prueba()
