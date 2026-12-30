"""Capas de sonido de Minecraft sobre _shared/tools/sfx_mix.py, con las recetas aprobadas en test-1.0-mc y ep02-golem-3-bloques.

    m = Minecraft(__file__, frames=960); m.cue(...); m.steps(...); m.receta("huevazo_cara", 137); m.render()
    x = External(__file__, frames=960);  x.cue(...); x.receta("huevazo_cara", 137); x.render()
receta(nombre, cuadro, db=0, pan=0, pitch=1, room=None): db y pan se suman, pitch multiplica y room cambia la sala. Cuadros como en el gesto.
Los nombres coinciden con los gestos de blender/mc_moves.py cuando es la misma acción. Comprobar: python tools/mc_sfx.py
Los sonidos del juego que falten en edit/sfx se extraen solos con mc-assets.ps1. Los de un mod salen de su .jar (MODS) con el evento de su sounds.json
y el nombre del mod delante: "the_sift.entity.blub.hop"; si el evento remite a uno del juego, se usa ese.
"""
import glob, json, os, re, subprocess, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../_shared/tools"))
import sfx_mix
from sfx_mix import World

HIT, SWISH = "impacts/hits/", "whooshes/swoosh/"
CELL = .22
# El usuario no quiere volver a oírlos (2026-12-27); ep04-sift ya estaba aprobado con uno.
VETADOS, YA_APROBADOS = {"entity.player.breath"}, {"ep04-sift"}
MODS = {"the_sift": os.path.expanduser("~/Downloads/mielon-s-the-sift-2.0.6-mc26.3-fabric.jar")}
HIERRO, CRUJE = "block.iron.hit", "item.armor.equip_iron"
STAFF = "whooshes/whoosh/swinging-staff-whoosh-low-"
PESO, METAL, SECO = "impacts/booms/boom-1-wav_e567288e.mp3", HIT + "metal-impact_13bad73f.mp3", HIT + "hit-impact_7f3dc6f7.mp3"

# nombre: [(cuadro, evento, db, pan, tono, sala, extras)]
JUEGO = {
    "golpe_nuca": [(-10, "entity.egg.throw", -17, .25), (0, "entity.turtle.egg_break", -7), (0, "entity.player.hurt", -8), (0, "entity.player.attack.strong", -14), (5, "block.sniffer_egg.crack", -21, -.1, 1.2)],
    "gallina_apunta": [(1, "entity.chicken.step", -20), (2, "entity.warden.heartbeat", -15), (13, "entity.warden.heartbeat", -12), (23, "entity.warden.heartbeat", -10), (32, "entity.warden.heartbeat", -8),
                       (7, "entity.chicken.ambient", -10, 0, .72), (14, "entity.parrot.fly", -17, -.2, .8, 0, dict(cut=.35)), (20, "item.crossbow.loading_start", -15, -.25, .9),
                       (28, "item.crossbow.loading_middle", -15, -.25, .85), (36, "item.crossbow.loading_end", -15, -.25, .9), (41, "entity.parrot.fly", -14, -.1, 1.1, 0, dict(cut=.3))],
    "huevazo_cara": [(-8, "entity.egg.throw", -10), (0, "entity.turtle.egg_break", -5, 0, .92), (0, "entity.player.hurt", -8, 0, .95), (12, "entity.turtle.egg_crack", -15, .15, 1.1), (17, "entity.turtle.egg_crack", -16, -.15, 1.2),
                     (23, "entity.player.big_fall", -11), (23, "block.grass.fall", -10), (27, "block.grass.hit", -20)],
    "oveja_esquila": [(19, "entity.sheep.shear", -7, -.1), (31, "entity.sheep.shear", -6, -.15, .94), (33, "entity.item.pickup", -13, -.2, .8), (38, "entity.player.hurt", -18, -.3, 1.1), (50, "block.wool.place", -12, .05)],
    "palpa_calva": [(10, "item.armor.equip_leather", -21), (18, "entity.player.attack.weak", -16, 0, 1.15), (24, "entity.player.attack.nodamage", -20, .1, 1.3), (27, "entity.player.attack.nodamage", -20, -.1, 1.35)],
    "sube_al_bote": [(0, "item.armor.equip_leather", -18, -.25, 1.2), (12, "block.wood.break", -6, -.1, .8), (12, "entity.player.attack.knockback", -10, -.1), (13, "entity.player.hurt", -9, -.2),
                     (20, "block.wood.fall", -8, -.1, .8), (24, "block.wood.step", -16, -.1, .8)],
    "rompe_mesa": [(0, "block.wood.break", -6, 0, 1, CELL)],
    "golpe_mesa": [(0, "block.wood.hit", -12, .05, 1, CELL)],
    "pone_mesa": [(0, "block.wood.place", -7, 0, 1, CELL)],
    "aldeano_celebra": [(-4, "block.amethyst_block.chime", -6, -.25, 1.1, CELL), (-3, "entity.experience_orb.pickup", -13, -.25, .9, CELL), (6, "entity.villager.ambient", -13, .35, 1.2, CELL), (13, "entity.villager.celebrate", -8, .4, 1.1, CELL),
                        (14, "entity.player.levelup", -13, 0, 1, CELL, dict(cut=1.3, fade=.5)), (20, "block.wood.fall", -13, .4, 1, CELL), (28, "block.wood.fall", -15, .4, 1.1, CELL)],
    "palmada": [(15, "entity.player.attack.weak", -11, .1, 1.1, CELL), (24, "entity.player.attack.weak", -11, .1, 1.18, CELL)],
    "punetazo_aldeano": [(0, "entity.player.attack.strong", -6, .1), (0, "entity.villager.hurt", -9, .3, 1, 0, dict(cut=.22)), (23, "block.wood.fall", -11, .6, .75)],
    "toca_puerta": [(0, "block.wood.hit", -9, .15, 1.15, 0, dict(cut=.2)), (8, "block.wood.hit", -10, .15, 1.2, 0, dict(cut=.2))],
    "pisada_golem": [(0, "entity.iron_golem.step", -7, .05, .95), (0, HIERRO, -12, .05, .76, 0, dict(cut=.2))],
    "pone_tierra": [(0, "block.gravel.place", -5, .25), (3, "block.gravel.step", -20, .25, 1, 0, dict(cut=.15))],
    "golem_pega_tierra": [(-16, CRUJE, -14, -.4, .6), (-2, "entity.iron_golem.attack", -14, -.1, .8), (0, "block.gravel.break", -3, .1, .7, 0, dict(cut=.3, fade=.1)), (0, HIERRO, -5, .1, .65)],
    "golem_cuenta": [(i * 8, "block.iron_trapdoor.open", -14, -.15, p, 0, dict(cut=.12, fade=.05)) for i, p in enumerate((.75, .66, .58))],
    "golem_pone_bloque": [(-30, CRUJE, -12, -.3, .6, 0, dict(cut=.35, fade=.12)), (-29, "block.gravel.place", -14, -.35, .85), (0, "entity.iron_golem.step", -2, -.15, .85),
                          (0, "block.gravel.break", -3, -.15, .65, 0, dict(cut=.3, fade=.1)), (0, HIERRO, -5, -.15, .6)],
    "golem_golpea": [(-11, CRUJE, -20, -.3, .6), (-2, "entity.iron_golem.attack", -19, -.1, .9), (0, HIERRO, -4, .1, .6), (0, "entity.player.attack.knockback", -9, .1, .8, 0, dict(cut=.15)), (0, "entity.player.hurt", -9, .15)],
}
EXTERNO = {
    "golpe_nuca": [(-2, SWISH + "swoosh-1", -20, .2), (0, HIT + "fruit-impact-3", -11), (0, HIT + "hit-impact", -16)],
    "gallina_apunta": [(1, HIT + "soft-cinematic-impact", -15, 0, .9, 0, dict(cut=1.8, fade=.8)), (42, "risers/tension/rise5-wav", -11, 0, 1, 0, dict(pre=1.7, cut=1.74, fade=.03))],
    "huevazo_cara": [(-2, SWISH + "swoosh-15-windy", -15), (0, HIT + "wet-impact", -9), (0, "impacts/booms/boom-1-wav_e567288e.mp3", -9), (8, "whooshes/deep-whoosh-1", -19, 0, .55, 0, dict(pre=.33, cut=1.0, fade=.4)),
                     (12, HIT + "fruit-impact-3", -19, .15, 1.25), (17, HIT + "fruit-impact-3", -20, -.15, 1.35), (23, HIT + "hit-impact", -11, 0, .6), (23, "impacts/impact_deep.wav", -14)],
    "oveja_esquila": [(20, SWISH + "fx-swoosh-knife-high-pitch", -20, -.1), (32, SWISH + "fx-swoosh-knife-high-pitch", -17, -.15, .9), (36, SWISH + "swoosh-3", -21, -.1, 1.2)],
    "sube_al_bote": [(9, SWISH + "swoosh-11-wav", -15, .3, .8, 0, dict(pre=.5, cut=.8)), (12, HIT + "door-wood-impact-hit-kick-open-sudden-ex", -7, -.1), (12, "impacts/impact_deep.wav", -10),
                     (20, "minecraft/chest/wooden-chest-lid-close-wav", -13, -.1, .8)],
    "rompe_mesa": [(0, HIT + "wood-impact", -13, .05, 1, .25)],
    "aldeano_celebra": [(-5, "whooshes/backwards-whoosh", -18, -.2, 1, 0, dict(pre=.4, cut=.44, fade=.03)), (-3, "risers/sweeps/logotone-03-sparkle-and-sweep", -18, -.25, 1.1, .15, dict(pre=.03, cut=1.2, fade=.8)),
                        (13, SWISH + "swoosh-10-wav", -21, .35, 1.2), (20, HIT + "hit-impact", -19, .35, .9, .25), (28, HIT + "hit-impact", -21, .35, .95, .25)],
    "palmada": [(15, HIT + "fruit-impact-3", -21, .1, 1.15, .25), (24, HIT + "fruit-impact-3", -21, .1, 1.22, .25)],
    "punetazo_aldeano": [(0, HIT + "punch-impact-sound-wav", -3, .1, 1, 0, dict(pre=0, cut=.2)), (0, SECO, -6, .1, 1, 0, dict(pre=0, cut=.25)), (0, PESO, -9, 0, 1, 0, dict(pre=0, cut=.25)), (23, SECO, -18, .5, .7)],
    "pisada_golem": [(0, PESO, -15, 0, 1, 0, dict(pre=0))],
    "golem_pega_tierra": [(-1, STAFF + "03-wav", -16, -.1), (0, PESO, -8, 0, .9, 0, dict(pre=0)), (0, METAL, -13, .1, .7, 0, dict(pre=0))],
    "golem_pone_bloque": [(0, PESO, -4, -.1, .8, 0, dict(pre=0)), (0, METAL, -9, -.15, .6, 0, dict(pre=0))],
    "golem_golpea": [(-1, STAFF + "05-wav", -14, -.1), (0, SECO, -4, .1, .75, 0, dict(pre=0, cut=.3, fade=.1)), (0, PESO, -3, 0, .9, 0, dict(pre=0, cut=.32, fade=.1)), (0, METAL, -8, .1, .75, 0, dict(pre=0)),
                     (9, SWISH + "swoosh-11-wav", -13, .1, 1, 0, dict(pre=.25)), (13, "risers/reversed-riser-wav", -17, .1, 1, 0, dict(pre=.5))],
}


class Receta:
    def receta(self, name, f, db=0, pan=0, pitch=1, room=None):
        for off, ev, d, p, t, r, extra in ((*c, *(0, 1, 0, {})[len(c) - 3:]) for c in self.recetas[name]):
            self.cue(f + off, ev, d + db, max(-1, min(1, p + pan)), t * pitch, r if room is None else room, **extra)


class Minecraft(Receta, World):
    name, recetas = "sfx-minecraft.wav", JUEGO

    def mod(self, ev):
        """Evento del juego al que remite uno del mod; si tiene archivos propios, los extrae y devuelve el mismo."""
        name, _, key = ev.partition(".")
        if name not in MODS:
            return ev
        out = f"{self.here}/sfx/sounds/events/{ev.replace('.', '_')}"
        with zipfile.ZipFile(MODS[name]) as z:
            sounds = [s if isinstance(s, dict) else {"name": s} for s in json.loads(z.read(f"assets/{name}/sounds.json"))[key]["sounds"]]
            if sounds[0].get("type") == "event":
                space, _, to = sounds[0]["name"].rpartition(":")
                return to if space == "minecraft" else self.mod(f"{name}.{to}")
            os.makedirs(out, exist_ok=True)
            for f in (s["name"].rpartition(":")[2] for s in sounds):
                wav = f"{out}/{os.path.basename(f)}.wav"
                if not os.path.exists(wav):
                    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "-", wav], input=z.read(f"assets/{name}/sounds/{f}.ogg"), check=True)
        return ev

    def found(self, ev):
        return sorted(glob.glob(f"{self.here}/sfx/sounds/events/{ev.replace('.', '_')}/*.wav"))

    find = found

    def render(self):
        bad = [(c["f"], c["event"]) for c in self.cues if c["event"] in VETADOS]
        assert not bad or os.path.basename(os.path.dirname(self.here)) in YA_APROBADOS, f"sonidos vetados por el usuario: {bad}"
        real = {ev: self.mod(ev) for ev in {c["event"] for c in self.cues}}
        for c in self.cues:
            c["event"] = real[c["event"]]
        lost = sorted({c["event"] for c in self.cues if not self.found(c["event"])})
        if lost:
            pat = "^(" + "|".join(re.escape(e) for e in lost) + ")$"
            subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", f"{HERE}/mc-assets.ps1", "-Get", pat, "-Kind", "sound", "-ToWav", "-Out", f"{self.here}/sfx"], check=True)
        super().render()


class External(Receta, sfx_mix.External):
    recetas = EXTERNO


APROBADO = {
    "test-1.0-mc": (960, {"golpe_nuca": 12, "gallina_apunta": 85, "huevazo_cara": 137, "oveja_esquila": 268, "palpa_calva": 320, "sube_al_bote": 425, "golpe_mesa": 617, "rompe_mesa": 629, "pone_mesa": 641, "aldeano_celebra": 714, "palmada": 764}),
    "ep02-golem-3-bloques": (779, {"punetazo_aldeano": 1, "toca_puerta": 51, "pisada_golem": 109, "pone_tierra": 323, "golem_pega_tierra": 439, "golem_cuenta": 638, "golem_pone_bloque": 697, "golem_golpea": 762}),
}


def check():
    """Cada receta, en su cuadro original, tiene que coincidir con lo aprobado en su episodio."""
    key = lambda c: repr(sorted((k, round(float(v), 4) if isinstance(v, (int, float)) else v) for k, v in c.items()))
    for cls, file in ((Minecraft, "sfx_minecraft.py"), (External, "sfx_externos.py")):
        assert set(cls.recetas) <= {n for _, at in APROBADO.values() for n in at}, "receta sin episodio aprobado"
        for ep, (frames, at) in APROBADO.items():
            script = os.path.join(HERE, "../episodes", ep, "edit", file)
            code, box = open(script, encoding="utf-8").read().replace("m.render()", ""), {"__file__": script}
            exec(code, box)
            ok, m, names = {key(c) for c in box["m"].cues}, cls(script, frames), [n for n in at if n in cls.recetas]
            for n in names:
                m.cues = []
                m.receta(n, at[n])
                bad = [c for c in m.cues if key(c) not in ok]
                assert not bad, (n, bad)
            print(ep, file, len(names), "recetas iguales a lo aprobado")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    check()
