"""
Template Matching Module

Find objects in images using template matching algorithms.
Supports all OpenCV template matching methods.
"""

import cv2
import numpy as np
from typing import List, Tuple, Optional
from enum import Enum


class MatchMethod(Enum):
    """Available template matching methods."""
    CCOEFF = cv2.TM_CCOEFF
    CCOEFF_NORMED = cv2.TM_CCOEFF_NORMED
    CCORR = cv2.TM_CCORR
    CCORR_NORMED = cv2.TM_CCORR_NORMED
    SQDIFF = cv2.TM_SQDIFF
    SQDIFF_NORMED = cv2.TM_SQDIFF_NORMED


class TemplateMatching:
    """
    Template Matching for finding objects in images.
    
    Example:
        >>> matcher = TemplateMatching("source.jpg", "template.jpg")
        >>> location, confidence = matcher.find_best_match()
        >>> print(f"Found at {location} with confidence {confidence}")
    """
    
    def __init__(self, source_image, template_image):
        """
        Initialize template matching.
        
        Args:
            source_image: Source image (path or numpy array)
            template_image: Template to search for (path or numpy array)
        """
        self.source = self._load_image(source_image)
        self.template = self._load_image(template_image)
        self.template_h, self.template_w = self.template.shape[:2]
    
    def _load_image(self, image, grayscale: bool = True) -> np.ndarray:
        """Load an image from path or return as-is if already an array."""
        if isinstance(image, str):
            flag = cv2.IMREAD_GRAYSCALE if grayscale else cv2.IMREAD_COLOR
            return cv2.imread(image, flag)
        return image
    
    def find_best_match(
        self,
        method: MatchMethod = MatchMethod.CCOEFF_NORMED
    ) -> Tuple[Tuple[int, int], float]:
        """
        Find the best matching location for the template.
        
        Args:
            method: Template matching method to use
            
        Returns:
            Tuple of (top_left_corner, confidence_score)
        """
        result = cv2.matchTemplate(self.source, self.template, method.value)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        
        # For SQDIFF methods, minimum is the best match
        if method in [MatchMethod.SQDIFF, MatchMethod.SQDIFF_NORMED]:
            return min_loc, 1 - min_val  # Invert for consistency
        
        return max_loc, max_val
    
    def find_all_matches(
        self,
        method: MatchMethod = MatchMethod.CCOEFF_NORMED,
        threshold: float = 0.8
    ) -> List[Tuple[int, int]]:
        """
        Find all locations where template matches above threshold.
        
        Args:
            method: Template matching method to use
            threshold: Minimum confidence threshold (0-1)
            
        Returns:
            List of (x, y) locations
        """
        result = cv2.matchTemplate(self.source, self.template, method.value)
        
        if method in [MatchMethod.SQDIFF, MatchMethod.SQDIFF_NORMED]:
            locations = np.where(result <= (1 - threshold))
        else:
            locations = np.where(result >= threshold)
        
        return list(zip(*locations[::-1]))  # Convert to (x, y) format
    
    def draw_matches(
        self,
        locations: List[Tuple[int, int]],
        color: Tuple[int, int, int] = (0, 255, 0),
        thickness: int = 2
    ) -> np.ndarray:
        """
        Draw rectangles around matched locations.
        
        Args:
            locations: List of top-left corner positions
            color: BGR color for rectangles
            thickness: Line thickness
            
        Returns:
            Image with rectangles drawn
        """
        img = self.source.copy()
        if len(img.shape) == 2:
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        
        for loc in locations:
            bottom_right = (loc[0] + self.template_w, loc[1] + self.template_h)
            cv2.rectangle(img, loc, bottom_right, color, thickness)
        
        return img

