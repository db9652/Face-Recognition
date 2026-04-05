# Face Recognition Photo Finder

A Python tool that finds all photos of a specific person within a gallery of individual and group shots.

## How it Works
1. Place **one** reference photo of the target person in the `input/` directory.
2. Place all the photos you want to search through (the "gallery") in the `gallery/` directory.
3. Run the script.
4. Matches are copied into the `results/` directory.

## Installation & Setup

This project requires Python 3.12+ and uses a virtual environment to manage dependencies safely.

```bash
# Clone the repository (if not already local)
cd /home/white/ai/Face-Recognition

# Create a virtual environment
python3 -m venv venv

# Install dependencies
./venv/bin/pip install face_recognition opencv-python "setuptools<71.0.0"
```

## Usage
```bash
./venv/bin/python3 main.py
```

## Configuration
You can adjust the matching strictness in `main.py` by changing the `tolerance` value:
- **Lower (0.4 - 0.5):** Stricter matching (fewer false positives).
- **Higher (0.6+):** Looser matching (more results, but may include similar-looking people).

## Project Structure
- `input/`: Target person's reference image.
- `gallery/`: Collection of photos to scan.
- `results/`: Output directory for matched photos.
- `main.py`: The core logic script.
- `TROUBLESHOOTING.md`: Common issues and fixes.
