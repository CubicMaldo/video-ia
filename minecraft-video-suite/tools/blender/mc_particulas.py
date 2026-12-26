"""Partículas planas que miran a la cámara, como en el juego: ni cubos ni giro. Llamar después de `camera(n, ...)`.

`burst` lleva los mismos argumentos que el de cubitos de mc_episode y lo sustituye: from mc_particulas import burst, particula
"""
import random

import bpy
from mathutils import Vector

import mc_lib as L
from mc_episode import SH, SHOTS, Build, move, vis


def _de_frente(n, o):
    cam = bpy.data.objects.get(f"CAM_{n:02d}")
    assert cam, f"plano {n}: crea la cámara antes que las partículas"
    c = o.constraints.new("COPY_ROTATION")
    c.target = cam
    o.visible_shadow = False
    return o


def burst(n, at, f, count=16, speed=.06, up=.05, size=.07, seed=1, mats=("#F7F3E3", "#F2B632"), life=18, bias=(0, 0, 0)):
    """Salpicadura de cuadritos planos: caen sin girar y desaparecen de golpe."""
    rnd = random.Random(seed)
    for i in range(count):
        t = mats[i % len(mats)]
        me = bpy.data.meshes.get("plana_" + t)
        if not me:
            b = Build("plana_" + t)
            b._face(Vector((-.5, -.5, 0)), Vector((.5, .5, 0)), (0, 0, 1), t)
            o = b.done(SH[n])
            o.data.name = "plana_" + t
        else:
            o = bpy.data.objects.new("plana", me)
            SH[n].objects.link(o)
        v = Vector([rnd.gauss(0, 1) for _ in range(3)]).normalized() * speed * rnd.uniform(.4, 1) + Vector(bias) + Vector((0, 0, up * rnd.uniform(.4, 1)))
        s, end = size * rnd.uniform(.6, 1.3), life - rnd.randrange(5)
        move(o, [(f + k, dict(loc=Vector(at) + v * k - Vector((0, 0, .0045 * k * k)), scale=s)) for k in range(end + 1)])
        vis(_de_frente(n, o), (f, min(f + end, SHOTS[n][1])))


def particula(n, nombre, size=.2):
    """Textura de textures/particle como un plano (corazón, humo, crítico). Se mueve con `move`."""
    k = "particula_" + nombre
    me = bpy.data.meshes.get(k)
    if not me:
        me = bpy.data.meshes.new(k)
        me.from_pydata([(-.5, -.5, 0), (.5, -.5, 0), (.5, .5, 0), (-.5, .5, 0)], [], [(0, 1, 2, 3)])
        for li, uv in zip(me.uv_layers.new(name="UVMap").data, ((0, 0), (1, 0), (1, 1), (0, 1))):
            li.uv = uv
        me.materials.append(L.material(k, L.tex("particle/" + nombre), True, .35))
    o = bpy.data.objects.new(nombre, me)
    SH[n].objects.link(o)
    o.scale = (size,) * 3
    return _de_frente(n, o)
