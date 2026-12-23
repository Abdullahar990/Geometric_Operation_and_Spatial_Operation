import json
import os
from pathlib import Path

import matplotlib
import pytest

matplotlib.use("Agg")
import cv2
import numpy as np

HERE = Path(__file__).parent


@pytest.fixture(scope="module")
def nb():
    """Runs the notebook's own code cells and returns its variables."""
    os.chdir(HERE)
    names = {}
    for cell in json.loads((HERE / "Geometric_Operation_and_Spatial_Operation.ipynb").read_text())["cells"]:
        if cell["cell_type"] == "code":
            exec("".join(cell["source"]), names)
    return names


def test_sizes(nb):
    height, width = nb["CV_image"].shape[:2]
    assert (nb["width"], nb["height"]) == (width, height)
    assert nb["new_resize_image_PIL"].size == (width * 2, height)
    assert nb["new_image_translated_CV"].shape == (height, width + 50, 3)
    assert nb["new_transalated_rotated_image"].shape == (height, width, 3)


def test_noise_is_small_and_does_not_wrap_around(nb):
    difference = np.abs(nb["new_image"].astype(int) - nb["CV_image"].astype(int))
    assert 8 < difference.mean() < 16  # sigma 15 has a mean absolute value of about 12
    assert difference.max() < 100  # a wrapped pixel jumps by about 250
