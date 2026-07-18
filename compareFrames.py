import cv2
import numpy as np


def find_non_shifted_pixels(
    frame0_path: str,
    frame2_path: str,
    output_path: str,
    shift_rows: int,
    tolerance: int = 20,
):
    """
    Compares frame0 with frame2.

    Pixels that do NOT match the same pixel shifted by shift_rows rows
    are set to black in the output. All other pixels are set to white.

    Parameters
    ----------
    frame0_path : str
        Path to frame_000000.png.
    frame2_path : str
        Path to frame_000002.png.
    output_path : str
        Path where the black-and-white output image will be saved.
    shift_rows : int
        Vertical pixel shift (default 6).
    tolerance : int
        Allowed color difference (Euclidean RGB distance).
    """

    img0 = cv2.imread(frame0_path)
    img2 = cv2.imread(frame2_path)

    if img0 is None or img2 is None:
        raise ValueError(
            "Could not open one of the images."
        )

    if img0.shape != img2.shape:
        raise ValueError(
            "Images have different dimensions."
        )

    h, w, _ = img0.shape

    # White background
    result = np.full(
        (h, w),
        255,
        dtype=np.uint8
    )

    # Only compare rows where a shifted pixel exists
    for y in range(h - shift_rows):
        for x in range(w):

            c1 = img0[y, x].astype(np.int16)
            c2 = img2[y + shift_rows, x].astype(np.int16)

            distance = np.linalg.norm(
                c1 - c2
            )

            if distance > tolerance:
                result[y, x] = 0

    # Bottom rows have no corresponding shifted pixels
    result[h - shift_rows:, :] = 0

    cv2.imwrite(
        output_path,
        result
    )

    print(
        f"Image saved as {output_path}"
    )