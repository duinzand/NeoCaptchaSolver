import cv2
import os


def extract_frames(
        video_path: str,
        output_dir: str,
        max_frames: int = None) -> int:
    """
    Extracts frames from an MP4 video and saves them as PNG files.

    Args:
        video_path: Path to the MP4 file.
        output_dir: Directory where the frames will be saved.
        max_frames: Maximum number of frames to extract.
                    None = extract all frames.

    Returns:
        The number of extracted frames.
    """

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError(
            f"Could not open video: {video_path}"
        )

    frame_count = 0

    while True:

        # Stop when the maximum number of frames is reached
        if max_frames is not None and frame_count >= max_frames:
            break

        success, frame = cap.read()

        if not success:
            break

        frame_path = os.path.join(
            output_dir,
            f"frame_{frame_count:06d}.png"
        )

        cv2.imwrite(
            frame_path,
            frame
        )

        frame_count += 1

    cap.release()

    return frame_count