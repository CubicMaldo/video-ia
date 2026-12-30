"""Pruebas unitarias rápidas de colab_render.py (sin conectar a Colab): python _shared/tools/test_colab_render.py"""
import hashlib
import json
import os
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import colab_render as CR

# 1. Parseo de rangos y cuadros sueltos
assert CR.cuadros("1-3,7,10-12") == [1, 2, 3, 7, 10, 11, 12]
assert CR.cuadros("5-5") == [5]
assert CR.cuadros("42") == [42]

# 2. Orden de trabajadores sin pisarse en la misma toma
assert CR.orden_worker(0, 2) == "fwd"
assert CR.orden_worker(1, 2) == "rev"
assert CR.orden_worker(2, 3) == "rot:2/3"

# 3. Escalado dinámico de Blenders (T4 estándar, T4 High-RAM, L4, VRAM ajustada, GPU saturada)
# T4 High-RAM (51 GB RAM, 8 vCPU, 15 GB VRAM): escena media cabe en 2 Blenders
ok, _ = CR.puede_otro(1, 2, faltan=100, cpus=8, rss_mb=4000, mem_avail_mb=44000, vram_used_mb=2400, vram_total_mb=15360, gpu_util=78)
assert ok, "En T4 High-RAM con holgura debe lanzar 2do Blender"

# T4 estándar (12.7 GB RAM, 2 vCPU): escena pesada (6.2 GB RSS -> quedan ~5 GB) NO debe lanzar 2do (riesgo OOM)
ok, motivo = CR.puede_otro(1, 2, faltan=100, cpus=2, rss_mb=6200, mem_avail_mb=5000, vram_used_mb=2500, vram_total_mb=15360, gpu_util=70)
assert not ok and "RAM" in motivo, f"Debió frenar por RAM: {motivo}"

# T4 estándar con escena ligera (3 GB RSS, 8 GB libres) y GPU al 65%: SÍ cabe un 2do Blender
ok, _ = CR.puede_otro(1, 2, faltan=100, cpus=2, rss_mb=3000, mem_avail_mb=8000, vram_used_mb=2000, vram_total_mb=15360, gpu_util=65)
assert ok, "En T4 estándar con escena ligera y GPU infrautilizada cabe 2do Blender"

# T4 estándar con GPU ya al 95%: NO sobresuscribir 2 vCPUs
ok, motivo = CR.puede_otro(1, 2, faltan=100, cpus=2, rss_mb=3000, mem_avail_mb=8000, vram_used_mb=2000, vram_total_mb=15360, gpu_util=95)
assert not ok and "GPU" in motivo, f"Debió frenar por GPU saturada en 2 vCPU: {motivo}"

# VRAM apretada: NO lanzar otro Blender
ok, motivo = CR.puede_otro(1, 2, faltan=100, cpus=8, rss_mb=3000, mem_avail_mb=40000, vram_used_mb=7000, vram_total_mb=15360, gpu_util=70)
assert not ok and "VRAM" in motivo, f"Debió frenar por VRAM: {motivo}"

# Quedan pocos cuadros (<10): no merece la pena arrancar otro Blender
ok, motivo = CR.puede_otro(1, 2, faltan=6, cpus=8, rss_mb=3000, mem_avail_mb=40000, vram_used_mb=2000, vram_total_mb=15360, gpu_util=60)
assert not ok and motivo == "cuadros"

# 4. Unión de trozos + limpieza + verificación SHA-256 y recoge() por lotes
with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp)
    CR.ROOT, CR.OUT, CR.FIN, CR.ENVIO, CR.LOG = d, d / "out", d / "fin.txt", d / "envio.json", d / "trabajo.log"
    CR.OUT.mkdir()
    datos = b"BLENDER-TEST" * 1000
    (d / "scene.000").write_bytes(datos[:4000])
    (d / "scene.001").write_bytes(datos[4000:])
    os.environ["PARTES"] = "2"
    os.environ["HUELLA"] = hashlib.sha256(datos).hexdigest()
    CR.une()
    assert (d / "scene.blend").read_bytes() == datos
    assert not (d / "scene.000").exists() and not (d / "scene.001").exists(), "Los trozos deben borrarse tras unir"
    # Repetir une() con scene.blend ya intacto no falla aunque ya no existan los trozos
    CR.une()

    # recoge() ignora archivos vacíos (en curso) y empaqueta por lotes
    (CR.OUT / "f_0001.png").write_bytes(b"png1")
    (CR.OUT / "f_0002.png").write_bytes(b"png2")
    (CR.OUT / "f_0003.png").write_bytes(b"")  # placeholder en curso
    os.environ["LOTE"] = "1"
    os.environ["RECIBIDO"] = "0"
    CR.recoge()
    with zipfile.ZipFile(d / "envio.zip") as z:
        assert z.namelist() == ["f_0001.png"]
    os.environ["RECIBIDO"] = "1"
    CR.recoge()
    with zipfile.ZipFile(d / "envio.zip") as z:
        assert z.namelist() == ["f_0002.png"]

print("bien")
