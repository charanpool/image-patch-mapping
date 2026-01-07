"""
Image Transforms Module

Provides geometric transformation functions for images.
"""

import cv2
import numpy as np
from typing import Tuple, Optional


def rotate_image(
    image,
    angle: float,
    center: Optional[Tuple[int, int]] = None,
    scale: float = 1.0
) -> np.ndarray:
    """
    Rotate an image by a given angle.
    
    Args:
        image: Input image (path or numpy array)
        angle: Rotation angle in degrees (positive = counter-clockwise)
        center: Center of rotation. If None, uses image center.
        scale: Scale factor for the resulting image
        
    Returns:
        Rotated image
    """
    if isinstance(image, str):
        img = cv2.imread(image)
    else:
        img = image
    
    height, width = img.shape[:2]
    
    if center is None:
        center = (width // 2, height // 2)
    
    rotation_matrix = cv2.getRotationMatrix2D(center, angle, scale)
    rotated = cv2.warpAffine(img, rotation_matrix, (width, height))
    
    return rotated


def rotate_bound(image, angle: float) -> np.ndarray:
    """
    Rotate an image and expand the canvas to fit the entire rotated image.
    
    Unlike rotate_image, this function adjusts the output size so that
    no part of the rotated image is cropped.
    
    Args:
        image: Input image (path or numpy array)
        angle: Rotation angle in degrees
        
    Returns:
        Rotated image with adjusted dimensions
    """
    if isinstance(image, str):
        img = cv2.imread(image)
    else:
        img = image
    
    height, width = img.shape[:2]
    center = (width // 2, height // 2)
    
    # Get rotation matrix
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    
    # Compute new bounding dimensions
    cos = np.abs(M[0, 0])
    sin = np.abs(M[0, 1])
    new_width = int((height * sin) + (width * cos))
    new_height = int((height * cos) + (width * sin))
    
    # Adjust the rotation matrix
    M[0, 2] += (new_width / 2) - center[0]
    M[1, 2] += (new_height / 2) - center[1]
    
    return cv2.warpAffine(img, M, (new_width, new_height))


def flip_image(image, direction: str = "horizontal") -> np.ndarray:
    """
    Flip an image horizontally or vertically.
    
    Args:
        image: Input image (path or numpy array)
        direction: "horizontal", "vertical", or "both"
        
    Returns:
        Flipped image
    """
    if isinstance(image, str):
        img = cv2.imread(image)
    else:
        img = image
    
    flip_codes = {
        "horizontal": 1,
        "vertical": 0,
        "both": -1
    }
    
    return cv2.flip(img, flip_codes.get(direction, 1))


def resize_image(
    image,
    width: Optional[int] = None,
    height: Optional[int] = None,
    scale: Optional[float] = None
) -> np.ndarray:
    """
    Resize an image by dimensions or scale factor.
    
    Args:
        image: Input image (path or numpy array)
        width: Target width (maintains aspect ratio if height is None)
        height: Target height (maintains aspect ratio if width is None)
        scale: Scale factor (overrides width/height if provided)
        
    Returns:
        Resized image
    """
    if isinstance(image, str):
        img = cv2.imread(image)
    else:
        img = image
    
    h, w = img.shape[:2]
    
    if scale is not None:
        new_width = int(w * scale)
        new_height = int(h * scale)
    elif width is not None and height is not None:
        new_width, new_height = width, height
    elif width is not None:
        ratio = width / w
        new_width = width
        new_height = int(h * ratio)
    elif height is not None:
        ratio = height / h
        new_height = height
        new_width = int(w * ratio)
    else:
        return img
    
    return cv2.resize(img, (new_width, new_height), interpolation=cv2.INTER_AREA)

