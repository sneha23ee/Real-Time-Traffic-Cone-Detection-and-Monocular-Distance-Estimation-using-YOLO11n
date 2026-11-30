import math

# Assumed camera parameters: calibrate before real-world use.
IMAGE_WIDTH = 640
HORIZONTAL_FOV = 70
CONE_REAL_HEIGHT = 0.5  # Assumed height in metres

FOCAL_LENGTH = IMAGE_WIDTH / (
    2 * math.tan(math.radians(HORIZONTAL_FOV / 2))
)

def estimate_distance(box_height, image_width):
    if box_height <= 0 or image_width <= 0:
        return None

    focal = FOCAL_LENGTH * image_width / IMAGE_WIDTH
    distance = focal * CONE_REAL_HEIGHT / box_height
    return round(distance, 2)
