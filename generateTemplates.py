from PIL import Image, ImageDraw, ImageFont
import os
import string


def templates_exist(template_dir: str,
                    letters=string.ascii_uppercase) -> bool:
    """
    Checks whether all letter templates are present.

    Parameters
    ----------
    template_dir : str
        Directory containing the templates.
    letters : str
        Letters that are expected to exist.

    Returns
    -------
    bool
        True if all templates exist, otherwise False.
    """

    if not os.path.exists(template_dir):
        return False

    for letter in letters:
        filename = os.path.join(
            template_dir,
            f"{letter}.png"
        )

        if not os.path.isfile(filename):
            return False

    return True


def generate_letter_templates(
        output_dir: str,
        font_path: str,
        font_size: int = 40,
        letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
    """
    Generates 50x50 letter templates based on a font.

    Parameters
    ----------
    output_dir : str
        Directory where the templates will be saved.
    font_path : str
        Path to the .ttf font file (Arial Bold).
    font_size : int
        Font size.
    letters : str
        Characters for which templates are generated.
    """

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    font = ImageFont.truetype(
        font_path,
        font_size
    )

    for char in letters:

        # Exact same size as used by the recognizer
        img = Image.new(
            "L",
            (50, 50),
            255
        )

        draw = ImageDraw.Draw(img)

        # Determine the dimensions of the character
        bbox = draw.textbbox(
            (0, 0),
            char,
            font=font
        )

        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]

        # Center the character on the 50x50 canvas
        x = (50 - w) // 2 - bbox[0]
        y = (50 - h) // 2 - bbox[1]

        # Draw the black character
        draw.text(
            (x, y),
            char,
            font=font,
            fill=0
        )

        img.save(
            os.path.join(
                output_dir,
                f"{char}.png"
            )
        )


def ensure_letter_templates(
        template_dir: str,
        font_path: str,
        font_size: int = 40):
    """
    Ensures that letter templates exist.
    Generates them only if they are missing.
    """

    if templates_exist(template_dir):
        print("Templates found. Generation skipped.")
        return

    print("Templates missing. Generating new templates...")

    generate_letter_templates(
        template_dir,
        font_path,
        font_size
    )

    print("Templates generated.")