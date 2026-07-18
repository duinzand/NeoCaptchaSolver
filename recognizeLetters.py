import cv2
import numpy as np
import os
import re


def recognize_letter(image_path: str, template_dir: str):
    """
    Recognizes a single letter image.

    Parameters
    ----------
    image_path : str
        Path to the image containing a single letter.
    template_dir : str
        Directory containing example letters (A.png, B.png, ...).

    Returns
    -------
    str
        Recognized letter.
    """

    # Load letter image
    img = cv2.imread(
        image_path,
        cv2.IMREAD_GRAYSCALE
    )

    if img is None:
        raise ValueError(
            "Could not open letter image."
        )

    # Convert to black and white
    _, img = cv2.threshold(
        img,
        128,
        255,
        cv2.THRESH_BINARY
    )

    # Normalize image size
    img = cv2.resize(
        img,
        (50, 50)
    )

    best_letter = None
    best_score = -1

    # Compare with all templates
    for filename in os.listdir(template_dir):

        if not filename.endswith(".png"):
            continue

        letter = os.path.splitext(filename)[0]

        template = cv2.imread(
            os.path.join(template_dir, filename),
            cv2.IMREAD_GRAYSCALE
        )

        _, template = cv2.threshold(
            template,
            128,
            255,
            cv2.THRESH_BINARY
        )

        template = cv2.resize(
            template,
            (50, 50)
        )

        # Compare pixels
        score = cv2.matchTemplate(
            img,
            template,
            cv2.TM_CCOEFF_NORMED
        )[0][0]

        if score > best_score:
            best_score = score
            best_letter = letter

    return best_letter


def recognize_all_letters(
        letters_dir: str,
        template_dir: str):
    """
    Recognizes all letters in a directory in the same order
    as they were saved by extract_letters().

    Parameters
    ----------
    letters_dir : str
        Directory containing individual letter images.
    template_dir : str
        Directory containing letter templates.

    Returns
    -------
    list
        List of recognized characters in the same order
        as the bounding boxes.
    """

    recognized = []

    # Collect only letter image files
    filenames = [
        filename
        for filename in os.listdir(letters_dir)
        if filename.endswith(".png")
    ]

    # Sort by number: letter_0.png, letter_1.png, ...
    filenames.sort(
        key=lambda x: int(
            re.search(r'\d+', x).group()
        )
    )

    for filename in filenames:

        character = recognize_letter(
            os.path.join(letters_dir, filename),
            template_dir
        )

        recognized.append(character)

    return recognized