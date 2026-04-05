import face_recognition
import cv2
import os
import shutil
import sys

# Paths
INPUT_DIR = "input"
GALLERY_DIR = "gallery"
RESULTS_DIR = "results"

def find_person():
    # 1. Get the reference image from input folder
    input_files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    if not input_files:
        print(f"Error: No image found in '{INPUT_DIR}' folder.")
        return
    
    reference_path = os.path.join(INPUT_DIR, input_files[0])
    print(f"Loading reference face from: {reference_path}")
    
    # 2. Encode the reference face
    ref_image = face_recognition.load_image_file(reference_path)
    ref_encodings = face_recognition.face_encodings(ref_image)
    
    if not ref_encodings:
        print("Error: No face found in the reference image.")
        return
    
    target_encoding = ref_encodings[0]
    
    # 3. Clean results folder
    for f in os.listdir(RESULTS_DIR):
        os.remove(os.path.join(RESULTS_DIR, f))

    # 4. Scan gallery
    gallery_files = [f for f in os.listdir(GALLERY_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    print(f"Scanning {len(gallery_files)} photos in gallery...")
    
    matches_found = 0
    for filename in gallery_files:
        image_path = os.path.join(GALLERY_DIR, filename)
        
        # Load gallery image
        current_image = face_recognition.load_image_file(image_path)
        
        # Find all faces in the current image (handles groups)
        face_locations = face_recognition.face_locations(current_image)
        face_encodings = face_recognition.face_encodings(current_image, face_locations)
        
        # Compare each face in the photo to our target
        match_in_photo = False
        for encoding in face_encodings:
            # Lower tolerance = stricter matching (default was 0.6)
            results = face_recognition.compare_faces([target_encoding], encoding, tolerance=0.5)
            if results[0]:
                match_in_photo = True
                break
        
        if match_in_photo:
            print(f"Match found! Saving: {filename}")
            shutil.copy(image_path, os.path.join(RESULTS_DIR, filename))
            matches_found += 1

    print(f"\nDone! Found {matches_found} matching photos. Check the '{RESULTS_DIR}' folder.")

if __name__ == "__main__":
    # Ensure directories exist
    os.makedirs(INPUT_DIR, exist_ok=True)
    os.makedirs(GALLERY_DIR, exist_ok=True)
    os.makedirs(RESULTS_DIR, exist_ok=True)
    
    find_person()
