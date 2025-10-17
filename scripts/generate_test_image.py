import numpy as np
import cv2

# Create a black image
width, height = 400, 100
image = np.zeros((height, width, 3), dtype=np.uint8)

# Write text on the image
text = "Hello, OCR!"
font = cv2.FONT_HERSHEY_SIMPLEX
font_scale = 1
font_color = (255, 255, 255)
thickness = 2
text_size = cv2.getTextSize(text, font, font_scale, thickness)[0]
text_x = (width - text_size[0]) // 2
text_y = (height + text_size[1]) // 2
cv2.putText(image, text, (text_x, text_y), font, font_scale, font_color, thickness)

# Save the image
output_path = "/Users/owoeo/Projects/python/task/tests/unit/ocr_test_image.png"
cv2.imwrite(output_path, image)

print(f"Image saved to {output_path}")
