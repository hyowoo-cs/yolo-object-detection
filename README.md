# YOLO Object Detection API

[![CI](https://github.com/hyowoo-cs/yolo-object-detection/actions/workflows/ci.yml/badge.svg)](https://github.com/hyowoo-cs/yolo-object-detection/actions/workflows/ci.yml)

A lightweight object detection API built using FastAPI and OpenCV.  
This project allows users to upload images and receive them back with labeled bounding boxes using YOLOv4.

## Features

- Upload an image and receive an annotated result
- Uses YOLOv4 and YOLOv4-tiny models via cvlib
- Returns image with detected objects and bounding boxes
- Interactive API testing through Swagger UI (/docs)

## Installation

1. Clone this repository:

```bash
git clone https://github.com/hyowoo-cs/yolo-object-detection.git
cd yolo-object-detection
```

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Server

To start the API server, run the following commands:

```bash
cd app
python main.py
```

Once the server is running, the API will be available at:

- Root: http://127.0.0.1:8000  
- Swagger UI: http://127.0.0.1:8000/docs

## API Usage

### Endpoint

```http
POST /predict
```

### Parameters

- `model`: Required. Choose between:
  - `yolov4`
  - `yolov4tiny`
- `file`: Required. An image file (`.jpg`, `.jpeg`, or `.png`)

### Response

Returns the uploaded image with detected objects and bounding boxes.  
The response is returned as `image/jpeg`.

### How to Test

1. Open your browser and go to: `http://127.0.0.1:8000/docs`
2. Expand the `/predict` endpoint
3. Click "Try it out"
4. Select a model and upload an image file
5. Click "Execute" to receive the result

## Project Structure

```
yolo-object-detection-api/
├── app/
│   ├── main.py             # FastAPI application entry point
│   └── detect.py           # YOLO object detection logic
├── images/                 # Sample input images (optional)
├── images_uploaded/        # Uploaded images from API (ignored by Git)
├── images_with_boxes/      # Output images with bounding boxes (ignored)
├── requirements.txt        # Python dependency list
├── .gitignore              # Git ignore rules
└── README.md               # Project documentation
```

## Dependencies

This project requires the following Python packages:

- fastapi
- uvicorn
- opencv-python
- cvlib
- numpy
- python-multipart
- nest_asyncio

All dependencies are listed in `requirements.txt`.

## License

This project is licensed under the MIT License.  
You are free to use, modify, and distribute it.



