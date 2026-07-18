import argparse

from extractFrames import extract_frames
from compareFrames import find_non_shifted_pixels
from denoise import remove_sparse_noise
from extractLetters import extract_letters
from generateTemplates import ensure_letter_templates
from recognizeLetters import recognize_all_letters
from drawBoxes import draw_letter_boxes
from createDirectories import create_directories


def main():

    parser = argparse.ArgumentParser(
        description="Recognize letters from a video."
    )

    parser.add_argument(
        "input",
        help="Path to input video (.mp4)"
    )

    args = parser.parse_args()

    input_video = args.input

    # Create required directories
    create_directories()

    # 1. Extract frames
    amount = extract_frames(
        input_video,
        "frames",
        max_frames=5
    )

    print(
        f"{amount} frames extracted."
    )


    # 2. Determine differences between frames
    find_non_shifted_pixels(
        "./frames/frame_000002.png",
        "./frames/frame_000004.png",
        "./differences/difference_000002_000004.png",
        6,
        20,
    )


    # 3. Remove noise
    remove_sparse_noise(
        "./differences/difference_000002_000004.png",
        "./differences-clean/difference_000002_000004-clean-08.png",
        window_size=7,
        min_density=0.9,
    )


    # 4. Extract letters
    boxes = extract_letters(
        "./differences-clean/difference_000002_000004-clean-08.png",
        "letters",
        min_pixels=80
    )

    print(boxes)


    # Windows: r"C:\Windows\Fonts\arialbd.ttf",
    # 5. Check/generate templates
    ensure_letter_templates(
        "templates",
        "./arialbd.ttf",
        font_size=80
    )


    # 6. Recognize letters
    letters = recognize_all_letters(
        "letters",
        "templates"
    )


    # 7. Draw boxes and recognized letters on original frame
    draw_letter_boxes(
        "./frames/frame_000004.png",
        boxes,
        letters,
        "./frames-wBox/frame_000004-boxes.png"
    )


    print("Recognized letters:")
    print(letters)


if __name__ == "__main__":
    main()