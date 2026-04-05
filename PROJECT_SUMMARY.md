# Face Recognition Project - Project Context & Summary
**Date:** Sunday, April 5, 2026

## Project Goal
Create a Python script that takes a reference face from one folder and finds all matching photos (both individual and group shots) in a gallery folder, then copies the matches to a results folder.

## Project Structure
- **Location:** `/home/white/ai/Face-Recognition/`
- **Folders:**
  - `input/`: Place the target person's photo here.
  - `gallery/`: Place all photos to be scanned here.
  - `results/`: Found matches are automatically copied here.
- **Environment:** Python 3.12 Virtual Environment located at `./venv/`.

## Setup & Libraries
- **Libraries installed:** `face_recognition`, `dlib`, `opencv-python`.
- **Note:** Installed via venv to comply with PEP 668 (externally-managed environment).

## How to Run
```bash
cd /home/white/ai/Face-Recognition
./venv/bin/python3 main.py
```

## Implementation Logic (`main.py`)
1. Loads the first image from `input/` and generates a 128-d face encoding.
2. Iterates through all images in `gallery/`.
3. Detects **all** faces in each gallery image (crucial for group photos).
4. Compares each face encoding to the target with a tolerance of 0.6.
5. Copies matching files to `results/`.

---
*Summary saved by White (Lone Wolf) for Blue.*
