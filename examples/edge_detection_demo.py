#!/usr/bin/env python3
"""
Edge Detection Demo

Demonstrates the edge detection capabilities of the image_patch_mapping package.
Shows Canny, Sobel, and Laplacian edge detection.
"""

import cv2
import sys
import os

# Add src to path for development
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from image_patch_mapping import CannyEdgeDetector, sobel_filter, laplacian_filter


def main():
    # Use a sample image (update path as needed)
    image_path = os.path.join(os.path.dirname(__file__), '..', 'images', 'samples', 'sample.jpg')
    
    # Check if image exists, otherwise use a default
    if not os.path.exists(image_path):
        print("Sample image not found. Please add an image to images/samples/")
        print("Or update the image_path variable in this script.")
        return
    
    # Load original image for display
    original = cv2.imread(image_path)
    
    # --- Canny Edge Detection ---
    print("Running Canny Edge Detection...")
    canny = CannyEdgeDetector(
        sigma=1.0,
        low_threshold=0.05,
        high_threshold=0.15
    )
    canny_edges = canny.detect(image_path)
    
    # --- Sobel Edge Detection ---
    print("Running Sobel Edge Detection...")
    sobel_x, sobel_y, sobel_mag = sobel_filter(image_path, ksize=5)
    
    # --- Laplacian Edge Detection ---
    print("Running Laplacian Edge Detection...")
    laplacian = laplacian_filter(image_path)
    
    # Display results
    cv2.imshow("Original", original)
    cv2.imshow("Canny Edges", canny_edges)
    cv2.imshow("Sobel X", cv2.convertScaleAbs(sobel_x))
    cv2.imshow("Sobel Y", cv2.convertScaleAbs(sobel_y))
    cv2.imshow("Laplacian", cv2.convertScaleAbs(laplacian))
    
    print("\nPress any key to close windows...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

