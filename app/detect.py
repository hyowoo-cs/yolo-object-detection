import cv2
import cvlib as cv
from cvlib.object_detection import draw_bbox

def detect_and_draw_box(filename, input_dir='images', output_dir='images_with_boxes', model="yolov4", confidence=0.5):
    """
    Detect common objects in the image and save it with bounding boxes.
    """
    img_path = f'{input_dir}/{filename}'
    img = cv2.imread(img_path)
    img = cv2.resize(img, (250, 250))

    bbox, label, conf = cv.detect_common_objects(img, confidence=confidence, model=model)
    output_image = draw_bbox(img, bbox, label, conf)

    save_path = f'{output_dir}/{filename}'
    cv2.imwrite(save_path, output_image)

    return output_image, label, conf
