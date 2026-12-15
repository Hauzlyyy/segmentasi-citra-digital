from pathlib import Path

import cv2
from matplotlib.figure import Figure
import numpy as np


FOLDER = Path(__file__).resolve().parent
FOLDER_HASIL = FOLDER / "hasil"


def baca_citra():
    path = FOLDER / "citra_uji_segmentasi.png"
    citra = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)
    if citra is None:
        raise ValueError(f"Citra tidak dapat dibaca: {path}")
    return citra


def simpan_png(nama, gambar):
    FOLDER_HASIL.mkdir(exist_ok=True)
    berhasil, data = cv2.imencode(".png", gambar)
    if not berhasil:
        raise OSError(f"Gagal menyandikan gambar {nama}")
    (FOLDER_HASIL / nama).write_bytes(data.tobytes())


def simpan_panel(nama, panel, kolom=2):
    baris = (len(panel) + kolom - 1) // kolom
    fig = Figure(figsize=(kolom * 4.5, baris * 3.3), layout="constrained")
    sumbu = fig.subplots(baris, kolom, squeeze=False).ravel()
    for ax, (judul, gambar) in zip(sumbu, panel):
        if gambar.ndim == 2:
            ax.imshow(gambar, cmap="gray", vmin=0, vmax=255, interpolation="nearest")
        else:
            warna = cv2.cvtColor(gambar, cv2.COLOR_BGR2RGB)
            ax.imshow(warna, interpolation="nearest")
        ax.set_title(judul)
    for ax in sumbu:
        ax.set_axis_off()
    FOLDER_HASIL.mkdir(exist_ok=True)
    fig.savefig(FOLDER_HASIL / nama, dpi=150)
