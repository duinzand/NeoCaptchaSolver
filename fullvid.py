import argparse
import os

from extractFrames import extract_frames
from compareEvenFrames import compare_even_frames
from denoise import remove_sparse_noise
from extractLetters import extract_letters
from generateTemplates import ensure_letter_templates
from recognizeLetters import recognize_all_letters
from drawBoxes import draw_letter_boxes
from createVideo import images_to_video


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


    # Create directories
    os.makedirs("differences", exist_ok=True)
    os.makedirs("differences-clean", exist_ok=True)
    os.makedirs("frames-wBox", exist_ok=True)


    # 1. Extract frames
    count = extract_frames(
        input_video,
        "frames"
    )

    print(
        f"{count} frames extracted."
    )


    # 2. Compare all even-numbered frames
    compare_even_frames(
        "frames",
        "differences",
        shift=6,
        threshold=20
    )


    # 3. Check/generate templates
    ensure_letter_templates(
        "templates",
        "./arialbd.ttf",
        font_size=80
    )


    # Process all difference images
    for difference in sorted(
        os.listdir("differences")
    ):

        if not difference.endswith(".png"):
            continue


        print(
            f"Processing {difference}"
        )


        difference_path = os.path.join(
            "differences",
            difference
        )


        # Generate name for cleaned file
        clean_name = difference.replace(
            ".png",
            "-clean-08.png"
        )

        clean_path = os.path.join(
            "differences-clean",
            clean_name
        )


        # 4. Remove noise
        remove_sparse_noise(
            difference_path,
            clean_path,
            window_size=7,
            min_density=0.9
        )


        # 5. Extract letters
        boxes = extract_letters(
            clean_path,
            "letters",
            min_pixels=80
        )


        if not boxes:
            continue


        # 6. Recognize letters
        letters = recognize_all_letters(
            "letters",
            "templates"
        )


        # Determine original frame
        #
        # difference_000002_000004.png
        # uses frame_000004.png
        #
        frame_number = difference.split("_")[-1]

        frame_number = frame_number.replace(
            ".png",
            ""
        )

        original_frame = os.path.join(
            "frames",
            f"frame_{frame_number}.png"
        )


        output_box_frame = os.path.join(
            "frames-wBox",
            f"frame_{frame_number}-boxes.png"
        )


        # 7. Draw boxes and recognized letters
        draw_letter_boxes(
            original_frame,
            boxes,
            letters,
            output_box_frame
        )


    # 8. Create output video
    images_to_video(
        "frames-wBox",
        "output_with_letters.mp4",
        fps=10
    )


    print(
        "Finished: output_with_letters.mp4"
    )


if __name__ == "__main__":
    main()