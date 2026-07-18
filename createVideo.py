import cv2
import os


def images_to_video(
        image_dir: str,
        output_path: str,
        fps: int = 10):
    """
    Creates an MP4 video from images in a directory.

    Parameters
    ----------
    image_dir : str
        Directory containing the images.
    output_path : str
        Output MP4 file path.
    fps : int
        Frames per second.
    """

    images = sorted(
        [
            f for f in os.listdir(image_dir)
            if f.endswith(".png")
        ]
    )

    if not images:
        raise ValueError(
            "No images found."
        )

    first = cv2.imread(
        os.path.join(image_dir, images[0])
    )

    height, width, _ = first.shape

    writer = cv2.VideoWriter(
        output_path,
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (width, height)
    )

    for image in images:

        frame = cv2.imread(
            os.path.join(image_dir, image)
        )

        writer.write(frame)

    writer.release()