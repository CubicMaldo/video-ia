"""Lo que comparten las secuencias de EPISODIO: planos, luz de cada uno, lugares y ayudas. Lo deja listo Storyboard; cambiarlo afecta a todas las secuencias."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools/blender"))
from mc_moves import *
from mc_look import burst
import mc_look as K
import mc_sets

PLANOS = {1: (1, 48, 12), 2: (49, 96, 60)}
LOOK = {1: "dia", 2: "dia"}
