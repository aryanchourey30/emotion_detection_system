from typing import Tuple

import cv2
import numpy as np
from fastapi import HTTPException, UploadFile


BoundingBox = Tuple[int, int, int, int]


async def upload_file_to_cv2_image(file: UploadFile) -> np.ndarray:
    contents = await file.read()
    image_array = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

    if image is None:
        raise HTTPException(status_code=400, detail="Could not decode image file.")

    return image


def crop_region(image: np.ndarray, box: BoundingBox) -> np.ndarray:
    x, y, width, height = box
    return image[y : y + height, x : x + width]
