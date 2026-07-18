import cv2
import numpy as np


def remove_sparse_noise(
    input_path: str,
    output_path: str,
    window_size: int = 5,
    min_density: float = 0.35,
):
    """
    Removes black pixels that are not part of a dense cluster.

    Parameters
    ----------
    input_path : str
        Black-and-white image (black letters, white background).
    output_path : str
        Path for the cleaned image.
    window_size : int
        Size of the square window (odd number, e.g. 5 or 7).
    min_density : float
        Minimum fraction of black pixels in the window required
        to keep a black pixel.
    """

    img = cv2.imread(
        input_path,
        cv2.IMREAD_GRAYSCALE
    )

    if img is None:
        raise ValueError(
            "Could not open image."
        )

    # Black = 1, white = 0
    black = (
        img == 0
    ).astype(np.uint8)

    kernel = np.ones(
        (window_size, window_size),
        np.float32
    )

    # Count the number of black pixels in the surrounding area
    density = cv2.filter2D(
        black.astype(np.float32),
        -1,
        kernel,
        borderType=cv2.BORDER_CONSTANT,
    )

    density /= window_size * window_size

    result = img.copy()

    # Only existing black pixels can be removed
    remove = (
        (black == 1) &
        (density < min_density)
    )

    result[remove] = 255

    cv2.imwrite(
        output_path,
        result
    )