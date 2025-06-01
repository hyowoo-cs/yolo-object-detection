import io
import os
import cv2
import numpy as np
import nest_asyncio
from enum import Enum
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
import cvlib as cv
from cvlib.object_detection import draw_bbox

app = FastAPI(title="YOLO Object Detection API")

class Model(str, Enum):
    yolov4 = "yolov4"
    yolov4tiny = "yolov4-tiny"

@app.get("/")
def home():
    return {"message": "API is running. Go to /docs for Swagger UI."}

@app.post("/predict")
def prediction(model: Model, file: UploadFile = File(...)):
    # Check file extension
    filename = file.filename
    if not filename.lower().endswith(('.jpg', '.jpeg', '.png')):
        raise HTTPException(status_code=415, detail="Unsupported file type.")

    # Read image and decode
    image_bytes = np.frombuffer(file.file.read(), np.uint8)
    image = cv2.imdecode(image_bytes, cv2.IMREAD_COLOR)

    # Run object detection
    bbox, label, conf = cv.detect_common_objects(image, model=model)
    output_image = draw_bbox(image, bbox, label, conf)

    # Save result
    os.makedirs("images_uploaded", exist_ok=True)
    save_path = f'images_uploaded/{filename}'
    cv2.imwrite(save_path, output_image)

    # Return result as image
    return StreamingResponse(open(save_path, "rb"), media_type="image/jpeg")

if __name__ == "__main__":
    nest_asyncio.apply()
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
