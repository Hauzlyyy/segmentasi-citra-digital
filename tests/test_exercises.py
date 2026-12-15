import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import cv2
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
GENERATOR = "Latihan_Praktikum_Segmentasi_Citra_Digital.py"
SYNTHETIC_IMAGE = "citra_uji_segmentasi.png"
EXERCISES = (
    GENERATOR,
    "Latihan_Segmentasi_Bunga_dan_Hewan.py",
    *(f"Tugas_{number}.py" for number in range(1, 6)),
    *(f"soal{number}.py" for number in range(1, 6)),
)

# Run every public entry point, replacing only the OpenCV window functions.
HEADLESS_RUNNER = """
from pathlib import Path
import runpy
import sys
from unittest.mock import Mock, patch

import cv2

source = Path(sys.argv[1])
sys.path.insert(0, str(source))
cv2.setNumThreads(2)
with patch.multiple(cv2, namedWindow=Mock(), resizeWindow=Mock(), imshow=Mock(),
                    waitKey=Mock(return_value=13), destroyAllWindows=Mock()):
    for filename in sys.argv[2:]:
        print(f"Running {filename}", flush=True)
        runpy.run_path(str(source / filename), run_name="__main__")
"""


class ExerciseTests(unittest.TestCase):
    def test_entry_points_generate_expected_images_from_another_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            outside = Path(temporary)
            source = outside / "project with spaces"
            source.mkdir()
            for script in ROOT.glob("*.py"):
                shutil.copy2(script, source)
            for filename in ("Citra_Bunga.jpg", "Citra_Hewan.jpg"):
                shutil.copy2(ROOT / filename, source)

            run = subprocess.run(
                [sys.executable, "-c", HEADLESS_RUNNER, str(source), *EXERCISES],
                cwd=outside,
                env={**os.environ, "MPLBACKEND": "Agg", "PYTHONIOENCODING": "utf-8"},
                capture_output=True,
                encoding="utf-8",
                timeout=540,
            )
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

            generated = source / "hasil"
            expected = {image.name for image in (ROOT / "hasil").glob("*.png")}
            self.assertEqual({image.name for image in generated.glob("*.png")}, expected)
            self.assertEqual(self.read_image(source / SYNTHETIC_IMAGE).shape, (400, 600, 3))
            for path in sorted(generated.glob("*.png")):
                with self.subTest(image=path.name):
                    image = self.read_image(path)
                    if "_mask_" in path.name or path.name == "05_garis_pemisah.png":
                        self.assertEqual(image.ndim, 2)
                        self.assertEqual(set(np.unique(image)), {0, 255})

    def read_image(self, path):
        image = cv2.imdecode(np.frombuffer(path.read_bytes(), np.uint8), cv2.IMREAD_UNCHANGED)
        self.assertIsNotNone(image, f"OpenCV could not decode {path.name}")
        return image
