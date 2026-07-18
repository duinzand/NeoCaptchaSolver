import os
import re

from compareFrames import find_non_shifted_pixels


def compare_even_frames(
        frames_dir: str,
        output_dir: str,
        shift: int = 6,
        threshold: int = 20):
    """
    Compares all consecutive even-numbered frames.

    Example:
        frame_000002.png + frame_000004.png
        frame_000004.png + frame_000006.png
        frame_000006.png + frame_000008.png

    Parameters
    ----------
    frames_dir : str
        Directory containing the frames.
    output_dir : str
        Directory where difference images are saved.
    shift : int
        Maximum pixel shift for comparison.
    threshold : int
        Difference threshold.
    """

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    # Find all frame files
    frames = []

    for filename in os.listdir(frames_dir):

        if filename.endswith(".png"):

            match = re.search(
                r"frame_(\d+)\.png",
                filename
            )

            if match:
                frame_number = int(
                    match.group(1)
                )

                # Only use even-numbered frames
                if frame_number % 2 == 0:
                    frames.append(
                        (frame_number, filename)
                    )

    # Sort by frame number
    frames.sort(
        key=lambda x: x[0]
    )

    # Compare frames pairwise
    for i in range(len(frames) - 1):

        frame1_num, frame1_file = frames[i]
        frame2_num, frame2_file = frames[i + 1]

        input1 = os.path.join(
            frames_dir,
            frame1_file
        )

        input2 = os.path.join(
            frames_dir,
            frame2_file
        )

        output = os.path.join(
            output_dir,
            f"difference_{frame1_num:06d}_{frame2_num:06d}.png"
        )

        print(
            f"Comparing {frame1_file} -> {frame2_file}"
        )

        find_non_shifted_pixels(
            input1,
            input2,
            output,
            shift,
            threshold
        )