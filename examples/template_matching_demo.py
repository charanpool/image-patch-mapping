#!/usr/bin/env python3
"""
Template Matching Demo

Demonstrates how to find objects in images using template matching.
"""

import cv2
import sys
import os

# Add src to path for development
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from image_patch_mapping import TemplateMatching
from image_patch_mapping.template_matching import MatchMethod


def main():
    # Update these paths to your images
    source_path = os.path.join(os.path.dirname(__file__), '..', 'images', 'samples', 'source.jpg')
    template_path = os.path.join(os.path.dirname(__file__), '..', 'images', 'samples', 'template.jpg')
    
    # Check if images exist
    if not os.path.exists(source_path) or not os.path.exists(template_path):
        print("Sample images not found.")
        print(f"Please add source.jpg and template.jpg to images/samples/")
        print("\nTo test template matching:")
        print("1. Add a source image (the full image)")
        print("2. Add a template image (the object to find)")
        return
    
    # Initialize template matching
    matcher = TemplateMatching(source_path, template_path)
    
    # Find best match
    print("Finding best match...")
    location, confidence = matcher.find_best_match(MatchMethod.CCOEFF_NORMED)
    print(f"Best match at: {location}")
    print(f"Confidence: {confidence:.2%}")
    
    # Find all matches above threshold
    print("\nFinding all matches above 80% confidence...")
    all_matches = matcher.find_all_matches(threshold=0.8)
    print(f"Found {len(all_matches)} matches")
    
    # Draw matches on image
    result = matcher.draw_matches([location], color=(0, 255, 0), thickness=2)
    
    # Display
    cv2.imshow("Template Matching Result", result)
    print("\nPress any key to close...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

