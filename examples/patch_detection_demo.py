#!/usr/bin/env python3
"""
Patch Detection Demo

Demonstrates how to find uniform patches in images.
"""

import cv2
import sys
import os

# Add src to path for development
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from image_patch_mapping import PatchDetector


def main():
    image_path = os.path.join(os.path.dirname(__file__), '..', 'images', 'samples', 'sample.jpg')
    
    if not os.path.exists(image_path):
        print("Sample image not found.")
        print("Please add an image to images/samples/")
        return
    
    # Initialize detector with 50x50 pixel patches
    detector = PatchDetector(patch_size=50, tolerance=5)
    
    # Find uniform patches
    print("Searching for uniform patches...")
    patches = detector.find_uniform_patches(image_path)
    print(f"Found {len(patches)} uniform patches")
    
    if patches:
        print(f"First patch at: {patches[0]}")
        
        # Highlight patches on image
        result = detector.highlight_patches(image_path, patches)
        
        cv2.imshow("Detected Patches", result)
        print("\nPress any key to close...")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("No uniform patches found. Try adjusting patch_size or tolerance.")


if __name__ == "__main__":
    main()

