"""
Image Patch Mapping - A toolkit for image processing and computer vision.

Modules:
    - edge_detection: Canny, Sobel, and Laplacian edge detectors
    - template_matching: Find objects in images using template matching
    - patch_detection: Detect and extract uniform regions
    - transforms: Image rotation and geometric transformations
"""

from .edge_detection import CannyEdgeDetector, sobel_filter, laplacian_filter
from .template_matching import TemplateMatching
from .patch_detection import PatchDetector
from .transforms import rotate_image

__version__ = "1.0.0"
__author__ = "Contributors"

__all__ = [
    "CannyEdgeDetector",
    "sobel_filter",
    "laplacian_filter",
    "TemplateMatching",
    "PatchDetector",
    "rotate_image",
]

