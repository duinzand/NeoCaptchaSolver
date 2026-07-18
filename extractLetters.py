import cv2
import numpy as np
import os


def extract_letters(input_path: str,
                    output_dir: str,
                    min_pixels: int = 100):
    """
    Extracts letters from a black-and-white image and sorts them
    from left to right.

    Parameters
    ----------
    input_path : str
        Image containing black letters on a white background.
    output_dir : str
        Directory where each extracted letter is saved.
    min_pixels : int
        Minimum size of a component to be considered a letter.

    Returns
    -------
    list
        List of bounding boxes (x, y, w, h) in reading order.
    """

    img = cv2.imread(
        input_path,
        cv2.IMREAD_GRAYSCALE
    )

    if img is None:
        raise ValueError(
            "Could not open image."
        )

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    # Black = foreground
    binary = (
        img == 0
    ).astype(np.uint8)

    num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(
        binary,
        connectivity=8
    )

    boxes = []

    # First collect all valid letter components
    for i in range(1, num_labels):   # label 0 = background

        x, y, w, h, area = stats[i]

        # Too flat -> likely a line, stroke, or noise
        if h < 15:
            continue

        # Too small area -> not a letter
        if area < min_pixels:
            continue

        boxes.append(
            (x, y, w, h)
        )

    # Sort by horizontal position (left to right)
    boxes.sort(
        key=lambda box: box[0]
    )

    # Save the letters after sorting
    for letter_nr, (x, y, w, h) in enumerate(boxes):

        letter = img[
            y:y+h,
            x:x+w
        ]

        cv2.imwrite(
            os.path.join(
                output_dir,
                f"letter_{letter_nr}.png"
            ),
            letter
        )

    return boxes