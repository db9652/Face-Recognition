# Troubleshooting Guide

Common issues encountered with this project and their solutions.

## `face_recognition_models` not found
**Symptom:** `Please install face_recognition_models with this command...`
**Fix:**
This is usually caused by an incompatibility with recent versions of `setuptools` in Python 3.12.
1. Force install an older version of `setuptools`:
   `./venv/bin/pip install "setuptools<71.0.0"`
2. Re-install the models directly from source:
   `./venv/bin/pip install --no-cache-dir git+https://github.com/ageitgey/face_recognition_models.git`

## `ModuleNotFoundError: No module named 'pkg_resources'`
**Symptom:** Python throws this error even after you've installed all libraries.
**Fix:**
`pkg_resources` was removed in `setuptools` v71.0.0. To fix this, you need to downgrade:
`./venv/bin/pip install "setuptools<71.0.0"`

## False Positives (Found the wrong person)
**Symptom:** Many photos of different people are in the `results/` folder.
**Fix:**
1. Open `main.py` and find the line: `tolerance=0.5`.
2. Change it to `0.4` or even `0.3` for very strict matching.
3. Ensure the reference image in `input/` is clear and front-facing.

## No Faces Found in Reference
**Symptom:** `Error: No face found in the reference image.`
**Fix:**
1. Ensure the photo in `input/` has a clear face without sunglasses, masks, or extreme angles.
2. Use a high-quality JPG or PNG.
