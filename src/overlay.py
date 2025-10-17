import cv2

class Overlay:
    def __init__(self, title="Debug Overlay"):
        self.title = title
        self.is_visible = False
        self.image = None

    def show(self):
        if not self.is_visible:
            cv2.namedWindow(self.title, cv2.WINDOW_NORMAL)
            self.is_visible = True

    def hide(self):
        if self.is_visible:
            cv2.destroyWindow(self.title)
            self.is_visible = False
            self.image = None

    def update_overlay(self, image):
        if self.is_visible:
            self.image = image.copy()
            cv2.imshow(self.title, self.image)
            cv2.waitKey(1)

    def draw_rectangle(self, x, y, width, height, color=(0, 255, 0), thickness=2):
        if self.is_visible and self.image is not None:
            cv2.rectangle(self.image, (x, y), (x + width, y + height), color, thickness)

    def draw_text(self, text, x, y, color=(0, 255, 0), font_scale=0.5, thickness=1):
        if self.is_visible and self.image is not None:
            cv2.putText(self.image, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, font_scale, color, thickness)

    def draw_click_marker(self, x, y, radius=10, color=(0, 0, 255), thickness=2, duration=0.5):
        if self.is_visible and self.image is not None:
            cv2.circle(self.image, (x, y), radius, color, thickness)
