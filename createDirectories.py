import os


def create_directories():
    """
    Creates required project directories if they do not already exist.
    """

    directories = [
        "differences",
        "differences-clean",
        "frames",
        "frames-wBox",
        "templates"
    ]

    for directory in directories:
        os.makedirs(
            directory,
            exist_ok=True
        )