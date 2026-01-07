"""
Patch Detection Module

Detect and extract uniform regions (patches) from images.
Useful for finding areas of consistent color or pattern.
"""

import cv2
import numpy as np
from typing import List, Tuple, Optional


class PatchDetector:
    """
    Detect uniform patches in images.
    
    A patch is considered uniform if all pixels within it
    have the same or similar values.
    
    Example:
        >>> detector = PatchDetector(patch_size=50)
        >>> patches = detector.find_uniform_patches("image.png")
        >>> print(f"Found {len(patches)} uniform patches")
    """
    
    def __init__(self, patch_size: int = 50, tolerance: int = 0):
        """
        Initialize the patch detector.
        
        Args:
            patch_size: Size of square patches to detect
            tolerance: Maximum difference between min and max pixel values
                      for a patch to be considered uniform
        """
        self.patch_size = patch_size
        self.tolerance = tolerance
    
    def find_uniform_patches(self, image) -> List[Tuple[int, int]]:
        """
        Find all uniform patches in the image.
        
        Args:
            image: Input image (path or numpy array)
            
        Returns:
            List of (row, col) coordinates for top-left corners of patches
        """
        if isinstance(image, str):
            img = cv2.imread(image, cv2.IMREAD_GRAYSCALE)
        else:
            img = image
            if len(img.shape) == 3:
                img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        height, width = img.shape
        patches = []
        
        for i in range(height - self.patch_size):
            for j in range(width - self.patch_size):
                patch = img[i:i + self.patch_size, j:j + self.patch_size]
                
                if np.max(patch) - np.min(patch) <= self.tolerance:
                    patches.append((i, j))
        
        return patches
    
    def extract_patch(self, image, row: int, col: int) -> np.ndarray:
        """
        Extract a patch from the image at given coordinates.
        
        Args:
            image: Input image
            row: Row index of top-left corner
            col: Column index of top-left corner
            
        Returns:
            Extracted patch as numpy array
        """
        if isinstance(image, str):
            img = cv2.imread(image)
        else:
            img = image
        
        return img[row:row + self.patch_size, col:col + self.patch_size].copy()
    
    def highlight_patches(
        self,
        image,
        patches: List[Tuple[int, int]],
        color: Tuple[int, int, int] = (0, 255, 0),
        thickness: int = 2
    ) -> np.ndarray:
        """
        Draw rectangles around detected patches.
        
        Args:
            image: Input image
            patches: List of (row, col) coordinates
            color: BGR color for rectangles
            thickness: Line thickness
            
        Returns:
            Image with highlighted patches
        """
        if isinstance(image, str):
            img = cv2.imread(image)
        else:
            img = image.copy()
            if len(img.shape) == 2:
                img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        
        for (row, col) in patches:
            top_left = (col, row)
            bottom_right = (col + self.patch_size, row + self.patch_size)
            cv2.rectangle(img, top_left, bottom_right, color, thickness)
        
        return img


def find_squares(image) -> List[np.ndarray]:
    """
    Find square-shaped contours in an image.
    
    Args:
        image: Input image (path or numpy array)
        
    Returns:
        List of contours representing squares
    """
    if isinstance(image, str):
        img = cv2.imread(image)
    else:
        img = image
    
    img = cv2.GaussianBlur(img, (3, 3), 0)
    squares = []
    
    for gray in cv2.split(img):
        for threshold in range(0, 255, 25):
            if threshold == 0:
                binary = cv2.Canny(gray, 0, 50, apertureSize=5)
                binary = cv2.dilate(binary, None)
            else:
                _, binary = cv2.threshold(gray, threshold, 255, cv2.THRESH_BINARY)
            
            contours, _ = cv2.findContours(binary, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
            
            for cnt in contours:
                cnt_len = cv2.arcLength(cnt, True)
                approx = cv2.approxPolyDP(cnt, 0.02 * cnt_len, True)
                
                if len(approx) == 4 and cv2.contourArea(approx) > 1000:
                    if cv2.isContourConvex(approx):
                        approx = approx.reshape(-1, 2)
                        # Check if angles are approximately 90 degrees
                        max_cos = max(
                            _angle_cos(approx[i], approx[(i+1) % 4], approx[(i+2) % 4])
                            for i in range(4)
                        )
                        if max_cos < 0.1:
                            squares.append(approx)
    
    return squares


def _angle_cos(p0: np.ndarray, p1: np.ndarray, p2: np.ndarray) -> float:
    """Calculate cosine of angle between three points."""
    d1 = (p0 - p1).astype(float)
    d2 = (p2 - p1).astype(float)
    return abs(np.dot(d1, d2) / np.sqrt(np.dot(d1, d1) * np.dot(d2, d2)))

