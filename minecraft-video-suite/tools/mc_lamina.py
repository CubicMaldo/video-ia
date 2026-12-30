"""Lámina por tomas: una franja por toma con cómo empieza, qué pasa y cómo termina; el plano visto desde arriba con el recorrido de cada personaje;
y, entre franjas, qué enlaza una toma con la siguiente. La dibuja `mc_shots.py lamina` cuando boards/lamina.json es un objeto:

    {"personajes": {"player": "Steve", "blub": "Frijol"},
     "tomas": [{"plano": 6, "lugar": "Charco, orilla oeste", "enlace": "Segundos después: llega huyendo", "quiere": "Steve: escapar. Frijol: jugar",
                "voz": "…", "cuadros": [[740, "Salta el charco"], [867, "El Blub lo cruza"]]}]}

El primer y el último cuadro de la toma salen siempre, aunque no se escriban. `enlace` dice de dónde viene la escena; sin él, un salto de lugar o de posición sale en rojo.
Prueba: python tools/mc_lamina.py"""
import json, math, textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

TINTA, GRIS, PAPEL, NARANJA, ROJO = "#1E1C18", "#5C574C", "#F1EEE6", "#C8501E", "#B3261E"
COLOR = {"player": "#1F5FBF", "blub": "#12A3B8"}
W, H, G, INFO, MAPA = 300, 533, 24, 460, 380
POR_PAGINA, SALTO, ANCHO_MAPA = 4, 6, 14


def fuente(t, negrita=False):
    return ImageFont.truetype("C:/Windows/Fonts/" + ("segoeuib.ttf" if negrita else "segoeui.ttf"), t)


def tipo(quien):
    return quien.rstrip("0123456789")


def cuadros(toma, shots):
    """[(cuadro, texto)] de la toma, con su principio y su final."""
    a, b = shots[toma["plano"]][:2]
    v = sorted(([f, t] for f, t in toma["cuadros"]), key=lambda x: x[0])
    if not v or v[0][0] > a + 8:
        v.insert(0, [a, "Así empieza"])
    if v[-1][0] < b - 8:
        v.append([b, "Así termina"])
    return v


def sentido(p):
    """Hacia dónde se mueve en pantalla al final o al principio de su recorrido: -1 izquierda, 1 derecha, 0 quieto."""
    x = [q[5] for q in p if q[5] is not None]
    return 0 if len(x) < 2 or abs(x[-1] - x[0]) < .12 else 1 if x[-1] > x[0] else -1


def enlaces(antes, luego):
    """Avisos de continuidad entre dos tomas a partir de su planta."""
    if antes["lugar"] != luego["lugar"]:
        return ["cambia de escenario"]
    out = []
    for k, p in antes["quien"].items():
        q = next((v for j, v in luego["quien"].items() if tipo(j) == tipo(k)), None)
        if not q:
            continue
        d = math.dist(p[-1][1:3], q[0][1:3])
        if luego["lugar"] and d > SALTO:
            out.append((k, f"aparece a {d:.0f} bloques de donde estaba"))
        s, t = sentido(p[-5:]), sentido(q[:5])
        if s and t and s != t:
            out.append((k, "llega en sentido contrario en pantalla"))
    return out


def mapa(planta, nombres):
    """Vista desde arriba: norte arriba, punto hueco donde empieza, flecha donde termina y el cono de la cámara."""
    im = Image.new("RGB", (MAPA, MAPA), "#E4DFD2")
    d = ImageDraw.Draw(im)
    pts = [q[1:3] for p in planta["quien"].values() for q in p]
    if not pts:
        return im
    x0, x1, y0, y1 = (f(q[k] for q in pts) for k in (0, 1) for f in (min, max))
    lado = max(ANCHO_MAPA, max(x1 - x0, y1 - y0) * 1.35)
    cx, cy, k = (x0 + x1) / 2, (y0 + y1) / 2, MAPA / lado
    P = lambda x, y: (MAPA / 2 + (x - cx) * k, MAPA / 2 - (y - cy) * k)
    for t, c in (("ichor", "#E05BB8"), ("portal", "#35C6D0")):
        for x, y, u, v in planta["suelo"].get(t, []):
            (a, b), (e, f) = P(x, v), P(u, y)
            d.rectangle((a, b, max(e, a + 3), max(f, b + 3)), fill=c)
    ojo = planta["camara"][-1]
    m, (ox, oy) = math.atan2(ojo[3], ojo[2]), P(*ojo[:2])
    r = MAPA * 1.5
    capa = Image.new("RGBA", im.size)
    ImageDraw.Draw(capa).polygon([(ox, oy)] + [(ox + r * math.cos(m + s * ojo[4]), oy - r * math.sin(m + s * ojo[4])) for s in (1, -1)], fill=(255, 255, 255, 110))
    im.paste(capa, (0, 0), capa)
    ox, oy = min(max(ox, 14), MAPA - 14), min(max(oy, 14), MAPA - 14)
    d.rectangle((ox - 11, oy - 8, ox + 11, oy + 8), fill=TINTA)
    d.text((ox, oy), "cám", font=fuente(11, True), fill="white", anchor="mm")
    for q, p in planta["quien"].items():
        c, v = COLOR.get(tipo(q), "#7A3E9D"), [P(*z[1:3]) for z in p]
        if len(v) > 1:
            d.line(v, fill=c, width=5, joint="curve")
        d.ellipse((v[0][0] - 8, v[0][1] - 8, v[0][0] + 8, v[0][1] + 8), outline=c, width=4, fill="white")
        lejos = next((z for z in reversed(v[:-1]) if math.dist(z, v[-1]) > 40), None) or (v[0] if math.dist(v[0], v[-1]) > 10 else None)
        (x, y) = v[-1]
        if lejos:
            g = math.atan2(y - lejos[1], x - lejos[0])
            d.polygon([(x + 16 * math.cos(g), y + 16 * math.sin(g))] + [(x + 13 * math.cos(g + s), y + 13 * math.sin(g + s)) for s in (2.3, -2.3)], fill=c)
        else:
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=c)
    for i, t in enumerate(dict.fromkeys(map(tipo, planta["quien"]))):
        d.text((12, 10 + 22 * i), nombres.get(t, t), font=fuente(17, True), fill=COLOR.get(t, "#7A3E9D"))
    d.line((MAPA - 14 - 5 * k, MAPA - 14, MAPA - 14, MAPA - 14), fill=TINTA, width=3)
    d.text((MAPA - 14, MAPA - 20), "5 bloques", font=fuente(14), fill=TINTA, anchor="rb")
    if planta["lugar"]:
        d.text((MAPA - 12, 8), "N ↑", font=fuente(17, True), fill=TINTA, anchor="ra")
    return im


def escribe(d, xy, texto, ancho, f, fill):
    """Texto partido en líneas; devuelve la altura siguiente."""
    x, y = xy
    for l in textwrap.wrap(texto, max(8, int(ancho / (f.size * .5)))):
        d.text((x, y), l, font=f, fill=fill)
        y += round(f.size * 1.3)
    return y


def alto_franja(t):
    """Alto de la franja, para que la voz de una toma larga no salga cortada."""
    lineas = lambda s, f: len(textwrap.wrap(s, int((INFO - 30) / (f * .5)))) * round(f * 1.3)
    return max(H + 210, 96 + MAPA + 40 + lineas(t.get("quiere", ""), 19) + lineas(f"«{t.get('voz', '')}»", 18))


def dibuja(ficha, shots, plantas, frame, fps, salida):
    """Escribe salida-1.jpg, salida-2.jpg… y devuelve (archivos, avisos)."""
    nombres, tomas, avisos = ficha.get("personajes", {}), ficha["tomas"], []
    seg = lambda f: f"{f / fps:.1f}".replace(".", ",")
    cols = max(len(cuadros(t, shots)) for t in tomas)
    ancho = G * 2 + INFO + cols * (W + G)
    franjas = []
    for i, t in enumerate(tomas):
        n, p, v = t["plano"], plantas[str(t["plano"])], cuadros(t, shots)
        a, b = shots[n][:2]
        im = Image.new("RGB", (ancho, alto_franja(t)), PAPEL)
        d = ImageDraw.Draw(im)
        saltos = [f"{nombres.get(tipo(x[0]), tipo(x[0]))} {x[1]}" if isinstance(x, tuple) else x for x in enlaces(plantas[str(tomas[i - 1]["plano"])], p)] if i else []
        mal = saltos and not t.get("enlace")
        if mal:
            avisos.append(f"plano {tomas[i - 1]['plano']} → {n}: {'; '.join(saltos)}, y `enlace` no lo explica")
        paso = (("CORTE · " if i else "ARRANQUE · ") + (t.get("enlace") or ("SIN EXPLICAR: " + "; ".join(saltos) if saltos else "mismo sitio, seguido"))) if i or t.get("enlace") else "ARRANQUE"
        d.text((G, 10), paso, font=fuente(22, True), fill=ROJO if mal else GRIS)
        d.rectangle((G, 46, ancho - G, 82), fill=NARANJA)
        d.text((G + 12, 64), f"Toma {n} · {seg(a - 1)} a {seg(b)} s · {t['lugar']}", font=fuente(22, True), fill="white", anchor="lm")
        d.text((ancho - G - 12, 64), "una sola toma, sin cortes", font=fuente(18), fill="white", anchor="rm")
        im.paste(mapa(p, nombres), (G, 96))
        y = escribe(d, (G, 96 + MAPA + 10), t.get("quiere", ""), INFO - 30, fuente(19, True), TINTA)
        escribe(d, (G, y + 6), f"«{t['voz']}»" if t.get("voz") else "Sin voz", INFO - 30, fuente(18), GRIS)
        for j, (f, txt) in enumerate(v):
            x = G + INFO + j * (W + G)
            im.paste(frame(f).resize((W, H), Image.LANCZOS), (x, 96))
            if j:
                d.polygon([(x - G + 3, 96 + H / 2 - 20), (x - 3, 96 + H / 2), (x - G + 3, 96 + H / 2 + 20)], fill=NARANJA)
            d.text((x, 96 + H + 6), f"{seg(f - 1)} s", font=fuente(18, True), fill=NARANJA)
            escribe(d, (x, 96 + H + 30), txt, W, fuente(18), TINTA)
        franjas.append(im)
    for viejo in salida.parent.glob(f"{salida.name}-[0-9]*.jpg"):
        viejo.unlink()
    hechos = []
    for k in range(0, len(franjas), POR_PAGINA):
        grupo = franjas[k:k + POR_PAGINA]
        im = Image.new("RGB", (ancho, sum(x.height for x in grupo) + 44), PAPEL)
        ImageDraw.Draw(im).text((G, 12), "Mapa visto desde arriba: círculo hueco = empieza, flecha = termina, blanco = lo que ve la cámara. En rojo, un salto sin explicar.", font=fuente(18), fill=GRIS)
        for j, x in enumerate(grupo):
            im.paste(x, (0, 44 + sum(y.height for y in grupo[:j])))
        hechos.append(salida.with_name(f"{salida.name}-{k // POR_PAGINA + 1}.jpg"))
        im.save(hechos[-1], quality=88)
    return hechos, avisos


if __name__ == "__main__":
    camina = lambda xs, y=0: [[i * 6, x, y, 0, 0, (x + 10) / 20] for i, x in enumerate(xs)]
    A = dict(lugar="P", quien={"player1": camina([0, 2, 4, 6])})
    assert enlaces(A, dict(lugar="P", quien={"player1": camina([6, 8, 9])})) == []
    assert [x[1] for x in enlaces(A, dict(lugar="P", quien={"player1": camina([-9, -7, -5])}))] == ["aparece a 15 bloques de donde estaba"]
    assert [x[1] for x in enlaces(A, dict(lugar="P", quien={"player1": camina([6, 3, 0])}))] == ["llega en sentido contrario en pantalla"]
    assert enlaces(A, dict(lugar="Q", quien={})) == ["cambia de escenario"]
    assert [f for f, _ in cuadros(dict(plano=1, cuadros=[[50, ""]]), {1: (1, 100)})] == [1, 50, 100]
    assert alto_franja({"quiere": "a", "voz": "b"}) == H + 210 < alto_franja({"voz": "palabra " * 90})
    print("bien")
