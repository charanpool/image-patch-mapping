"""
Edge Detection Module

Provides implementations for various edge detection algorithms:
- Canny Edge Detection (from scratch)
- Sobel Filter
- Laplacian Filter
"""

import numpy as np
import cv2
from scipy.ndimage import convolve
from scipy.ndimage import gaussian_filter


class CannyEdgeDetector:
    """
    Canny Edge Detector implementation from scratch.
    
    The Canny edge detector is a multi-stage algorithm:
    1. Gaussian smoothing to reduce noise
    2. Gradient calculation using Sobel operators
    3. Non-maximum suppression for edge thinning
    4. Double thresholding to identify strong/weak edges
    5. Edge tracking by hysteresis
    
    Example:
        >>> detector = CannyEdgeDetector()
        >>> edges = detector.detect("image.jpg")
    """
    
    def __init__(
        self,
        sigma: float = 1.0,
        kernel_size: int = 5,
        low_threshold: float = 0.05,
        high_threshold: float = 0.15,
        weak_pixel: int = 75,
        strong_pixel: int = 255
    ):
        """
        Initialize the Canny Edge Detector.
        
        Args:
            sigma: Standard deviation for Gaussian blur
            kernel_size: Size of the Gaussian kernel
            low_threshold: Lower threshold ratio for hysteresis
            high_threshold: Upper threshold ratio for hysteresis
            weak_pixel: Intensity value for weak edges
            strong_pixel: Intensity value for strong edges
        """
        self.sigma = sigma
        self.kernel_size = kernel_size
        self.low_threshold = low_threshold
        self.high_threshold = high_threshold
        self.weak_pixel = weak_pixel
        self.strong_pixel = strong_pixel
    
    def _gaussian_kernel(self, size: int, sigma: float) -> np.ndarray:
        """Create a Gaussian kernel for smoothing."""
        size = int(size) // 2
        x, y = np.mgrid[-size:size+1, -size:size+1]
        normal = 1 / (2.0 * np.pi * sigma**2)
        kernel = np.exp(-((x**2 + y**2) / (2.0 * sigma**2))) * normal
        return kernel
    
    def _sobel_filters(self, img: np.ndarray) -> tuple:
        """Apply Sobel filters to compute gradient magnitude and direction."""
        Kx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], np.float32)
        Ky = np.array([[1, 2, 1], [0, 0, 0], [-1, -2, -1]], np.float32)
        
        Ix = convolve(img, Kx)
        Iy = convolve(img, Ky)
        
        magnitude = np.hypot(Ix, Iy)
        magnitude = magnitude / magnitude.max() * 255
        direction = np.arctan2(Iy, Ix)
        
        return magnitude, direction
    
    def _non_max_suppression(self, img: np.ndarray, direction: np.ndarray) -> np.ndarray:
        """Thin edges by keeping only local maxima."""
        M, N = img.shape
        result = np.zeros((M, N), dtype=np.int32)
        angle = direction * 180.0 / np.pi
        angle[angle < 0] += 180
        
        for i in range(1, M - 1):
            for j in range(1, N - 1):
                q, r = 255, 255
                
                # Angle 0
                if (0 <= angle[i, j] < 22.5) or (157.5 <= angle[i, j] <= 180):
                    q = img[i, j + 1]
                    r = img[i, j - 1]
                # Angle 45
                elif 22.5 <= angle[i, j] < 67.5:
                    q = img[i + 1, j - 1]
                    r = img[i - 1, j + 1]
                # Angle 90
                elif 67.5 <= angle[i, j] < 112.5:
                    q = img[i + 1, j]
                    r = img[i - 1, j]
                # Angle 135
                elif 112.5 <= angle[i, j] < 157.5:
                    q = img[i - 1, j - 1]
                    r = img[i + 1, j + 1]
                
                if (img[i, j] >= q) and (img[i, j] >= r):
                    result[i, j] = img[i, j]
        
        return result
    
    def _threshold(self, img: np.ndarray) -> np.ndarray:
        """Apply double thresholding to classify edges."""
        high = img.max() * self.high_threshold
        low = high * self.low_threshold
        
        M, N = img.shape
        result = np.zeros((M, N), dtype=np.int32)
        
        strong_i, strong_j = np.where(img >= high)
        weak_i, weak_j = np.where((img >= low) & (img < high))
        
        result[strong_i, strong_j] = self.strong_pixel
        result[weak_i, weak_j] = self.weak_pixel
        
        return result
    
    def _hysteresis(self, img: np.ndarray) -> np.ndarray:
        """Track edges by hysteresis."""
        M, N = img.shape
        weak = self.weak_pixel
        strong = self.strong_pixel
        
        for i in range(1, M - 1):
            for j in range(1, N - 1):
                if img[i, j] == weak:
                    # Check if any neighbor is strong
                    neighbors = [
                        img[i + 1, j - 1], img[i + 1, j], img[i + 1, j + 1],
                        img[i, j - 1], img[i, j + 1],
                        img[i - 1, j - 1], img[i - 1, j], img[i - 1, j + 1]
                    ]
                    if strong in neighbors:
                        img[i, j] = strong
                    else:
                        img[i, j] = 0
        
        return img
    
    def detect(self, image) -> np.ndarray:
        """
        Detect edges in the given image.
        
        Args:
            image: Path to image file or numpy array (grayscale)
            
        Returns:
            Edge-detected image as numpy array
        """
        # Load image if path is provided
        if isinstance(image, str):
            img = cv2.imread(image, cv2.IMREAD_GRAYSCALE)
        else:
            img = image
            if len(img.shape) == 3:
                img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        img = img.astype(np.float64)
        
        # Step 1: Gaussian smoothing
        kernel = self._gaussian_kernel(self.kernel_size, self.sigma)
        smoothed = convolve(img, kernel)
        
        # Step 2: Gradient calculation
        magnitude, direction = self._sobel_filters(smoothed)
        
        # Step 3: Non-maximum suppression
        suppressed = self._non_max_suppression(magnitude, direction)
        
        # Step 4: Double thresholding
        thresholded = self._threshold(suppressed)
        
        # Step 5: Edge tracking by hysteresis
        edges = self._hysteresis(thresholded)
        
        return edges.astype(np.uint8)


def sobel_filter(image, ksize: int = 5) -> tuple:
    """
    Apply Sobel filter to detect edges.
    
    Args:
        image: Input image (path or numpy array)
        ksize: Kernel size for Sobel operator
        
    Returns:
        Tuple of (sobel_x, sobel_y, magnitude)
    """
    if isinstance(image, str):
        img = cv2.imread(image, cv2.IMREAD_GRAYSCALE)
    else:
        img = image
        if len(img.shape) == 3:
            img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    sobel_x = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=ksize)
    sobel_y = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=ksize)
    magnitude = np.hypot(sobel_x, sobel_y)
    
    return sobel_x, sobel_y, magnitude


def laplacian_filter(image) -> np.ndarray:
    """
    Apply Laplacian filter for edge detection.
    
    Args:
        image: Input image (path or numpy array)
        
    Returns:
        Laplacian-filtered image
    """
    if isinstance(image, str):
        img = cv2.imread(image, cv2.IMREAD_GRAYSCALE)
    else:
        img = image
        if len(img.shape) == 3:
            img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    return cv2.Laplacian(img, cv2.CV_64F)

