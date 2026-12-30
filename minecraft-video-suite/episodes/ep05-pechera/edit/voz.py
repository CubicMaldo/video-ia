"""Voz de ep05-pechera: cada frase en el cuadro de su acción del borrador v3. Motor y órdenes: episodes/ep04-sift/edit/voz.py.

    python voz.py | tomas [n…] | corrido | pedir n…
"""
import importlib.util, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("voz04", AQUI.parents[1] / "ep04-sift/edit/voz.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
SECO, PRISA, BAJO, ASOMBRO = v.SECO, v.PRISA, v.BAJO, v.ASOMBRO
v.AQUI, v.CUADROS = AQUI, 3593
v.GUION = [
    (1, "g01", 1, SECO, "Ni con netherita encantada sobrevives a este charco."),
    (114, "g01", 1, SECO, "Yo no sabía eso."),
    (151, "g01", 1, BAJO, "Pero Frijol dejó de roncar."),
    (209, "g01", 1, BAJO, "Creí que extrañaba su casa."),
    (268, "g02", 1, ASOMBRO, "Así que me puse netherita y volvimos al Sift."),
    (340, "g01", 1, ASOMBRO, "Salimos a un bosque de coral."),
    (398, "g01", 1, ASOMBRO, "Frijol se echó al primer charco como si fuera jacuzzi."),
    (490, "g01", 1, SECO, "Yo metí un pie confiado."),
    (560, "g01", 1, SECO, "Me quemó igual."),
    (606, "g02", 1, SECO, "Segunda regla del Sift:"),
    (636, "g01", 1, SECO, "la armadura no cuenta."),
    (674, "g01", 1, ASOMBRO, "Más adelante vimos un campamento abandonado."),
    (740, "g01", 1, SECO, "Alguien ahí tenía que saber cómo aguantar ese líquido."),
    (816, "g01", 1, SECO, "Revisé todo."),
    (852, "g01", 1, ASOMBRO, "Frijol se sentó encima de un cofre escondido."),
    (938, "g01", 1, SECO, "Adentro solo había un mapa."),
    (1031, "g02", 1, ASOMBRO, "El mapa llevaba a una guarida enterrada."),
    (1086, "g02", 1, BAJO, "Todo oscuro, lleno de sculk y ni un ruido."),
    (1165, "g01", 1, BAJO, "Hasta que algo me arañó."),
    (1205, "g01", 1, SECO, "La netherita aguantó."),
    (1262, "g01", 1, SECO, "Me sentí intocable."),
    (1300, "g01", 1, PRISA, "Entonces otro me disparó un alma desde lejos."),
    (1362, "g02", 1, SECO, "Esa sí atravesó."),
    (1390, "g01", 1, SECO, "Tres corazones menos."),
    (1430, "g01", 1, SECO, "Primer cofre, carne cruda."),
    (1476, "g01", 1, SECO, "Segundo, sculk."),
    (1524, "g02", 1, ASOMBRO, "En el tercero, un libro que decía Absorción de almas dos."),
    (1620, "g01", 1, SECO, "Ni idea de qué hacía."),
    (1680, "g01", 1, SECO, "Y arranqué un bloque bonito, de recuerdo."),
    (1737, "g01", 1, SECO, "Igual se lo puse a la pechera."),
    (1768, "g02", 1, SECO, "Planté un yunque en una cueva de sculk."),
    (1905, "g01", 1, SECO, "No fue mi mejor idea."),
    (1968, "g01", 1, PRISA, "Salimos corriendo."),
    (2014, "n02", 1, PRISA, "Iba corriendo sin mirar y caí entero en un charco de ese líquido."),
    (2124, "g01", 1, BAJO, "Me quedaban seis corazones."),
    (2172, "g01", 1, BAJO, "Cerré los ojos y me despedí de Frijol."),
    (2240, "g01", 1, SECO, "Pero no me morí."),
    (2280, "g01", 1, ASOMBRO, "Mis corazones empezaron a subir."),
    (2324, "g01", 1, ASOMBRO, "Lento, pero subían."),
    (2358, "g01", 1, SECO, "Toda esa netherita, y me salvó el libro."),
    (2416, "g01", 1, SECO, "Yo ya me sentía invencible, flotando como rey."),
    (2484, "n05", .93, PRISA, "Hasta que Frijol salió disparado a la salida."),
    (2543, "g01", 1, PRISA, "Corrí detrás, empapado."),
    (2590, "g01", 1, BAJO, "Pensé que había encontrado su casa."),
    (2645, "g01", 1, BAJO, "Que ahora sí me tocaba dejarlo ir."),
    (2726, "g01", 1, SECO, "Frenó en seco."),
    (2756, "g01", 1, SECO, "No extrañaba su casa."),
    (2795, "g01", 1, ASOMBRO, "Extrañaba a otro redondo."),
    (2840, "g01", 1, ASOMBRO, "Se subieron uno encima del otro y los dos voltearon a verme."),
    (2926, "g01", 1, SECO, "Les expliqué muy serio que en mi casa no cabían dos."),
    (3052, "g01", 1, SECO, "Antes de dormir, decoré el patio."),
    (3096, "g01", 1, SECO, "Puse mi bloque y le encajé una calabaza."),
    (3198, "g01", 1, SECO, "Ahora roncan en estéreo."),
    (3238, "g01", 1, SECO, "Yo duermo en la esquina."),
    (3300, "g01", 1, BAJO, "Hasta que dejaron de roncar."),
    (3346, "g02", 1, BAJO, "Afuera, mi adorno estaba cantando."),
    (3392, "g02", 1, BAJO, "Y del suelo salió alguien."),
    (3438, "g01", 1, ASOMBRO, "Era el mob que vi en la Ancient City."),
    (3484, "g01", 1, BAJO, "Y trae algo."),
    (3507, "g02", 1, SECO, "¿Qué quiere a cambio?"),
    (3543, "n04", 1.12, PRISA, "Comenta Frijol y sigue para ver más."),
]

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:2] == ["pedir"]:
        v.pide([int(n) - 1 for n in sys.argv[2:]])
    elif sys.argv[1:2] == ["corrido"]:
        v.corrido()
    elif sys.argv[1:2] == ["tomas"]:
        b = v.banco()
        cuales = {int(n) for n in sys.argv[2:]} or range(1, len(v.GUION) + 1)
        for i, (cuadro, toma, vel, _, t) in enumerate(v.GUION, 1):
            if i in cuales:
                sig = v.GUION[i][0] if i < len(v.GUION) else v.CUADROS
                print(i, cuadro, f"cabe {sig - cuadro}", t, "|", *(f"{k}{'*' * (k == toma)}={len(y) / v.SR * v.FPS / v.VEL:.0f}" for k, y in b.get(v.limpia(t), {}).items()))
    else:
        v.monta()
