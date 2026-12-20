import os
import shutil
import subprocess
import time
import zipfile
from pathlib import Path

VERSION = "4.5.18"
ROOT = Path("/content")
HOME = ROOT / f"blender-{VERSION}-linux-x64"

start, end = int(os.environ["START"]), int(os.environ["END"])
engine = os.environ.get("ENGINE", "")


def sh(*cmd):
    subprocess.run([str(c) for c in cmd], check=True)


if not (HOME / "blender").exists():
    sh("apt-get", "install", "-qq", "-y", "libegl1", "libgl1", "libsm6", "libxi6",
       "libxxf86vm1", "libxfixes3", "libxrender1", "libxkbcommon0")
    url = f"https://download.blender.org/release/Blender4.5/blender-{VERSION}-linux-x64.tar.xz"
    sh("wget", "-q", url, "-O", ROOT / "blender.tar.xz")
    sh("tar", "-xf", ROOT / "blender.tar.xz", "-C", ROOT)

sh("nvidia-smi", "-L")

# Colab trae libEGL_nvidia sin registrarla en glvnd: sin esto EEVEE renderiza por CPU con Mesa.
Path("/usr/share/glvnd/egl_vendor.d/10_nvidia.json").write_text(
    '{"file_format_version": "1.0.0", "ICD": {"library_path": "libEGL_nvidia.so.0"}}'
)

out = ROOT / "out"
shutil.rmtree(out, ignore_errors=True)
out.mkdir()

cmd = [HOME / "blender", "-b", ROOT / "scene.blend", "--python-exit-code", "1"]
if engine:
    cmd += ["-E", engine]
cmd += ["-o", out / "f_####", "-F", "PNG", "-x", "1", "-s", start, "-e", end, "-a"]
if engine == "CYCLES":
    cmd += ["--", "--cycles-device", "OPTIX"]
usage = ROOT / "gpu_mem.txt"
with usage.open("w") as log:
    monitor = subprocess.Popen(
        ["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits", "-l", "1"], stdout=log)
    began = time.monotonic()
    try:
        sh(*cmd)
    finally:
        monitor.terminate()
        monitor.wait()

peak = max((int(x) for x in usage.read_text().split()), default=0)
print(f"RENDER {time.monotonic() - began:.0f}s, pico de memoria GPU {peak} MiB", flush=True)
if peak < 200:
    raise SystemExit("La GPU no se uso: Blender esta renderizando por CPU.")

frames = sorted(out.glob("f_*.png"))
if len(frames) != end - start + 1:
    raise SystemExit(f"Se esperaban {end - start + 1} frames, hay {len(frames)}")

with zipfile.ZipFile(ROOT / f"chunk_{start}.zip", "w", zipfile.ZIP_STORED) as z:
    for f in frames:
        z.write(f, f.name)
