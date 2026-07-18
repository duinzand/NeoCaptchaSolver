import cv2


def draw_letter_boxes(
        image_path: str,
        boxes: list,
        letters: list,
        output_path: str):

    img = cv2.imread(image_path)

    if img is None:
        raise ValueError(
            "Could not open original image."
        )


    if len(boxes) != len(letters):
        print(
            f"Warning: "
            f"{len(boxes)} boxes, "
            f"{len(letters)} letters."
        )


    for i, (x, y, w, h) in enumerate(boxes):

        if i < len(letters):
            letter = letters[i]
        else:
            letter = "?"


        cv2.rectangle(
            img,
            (x, y),
            (x+w, y+h),
            (0,255,0),
            2
        )


        cv2.putText(
            img,
            letter,
            (x, y-5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,255,0),
            2
        )


    cv2.imwrite(
        output_path,
        img
    )