import mss
import numpy as np
import cv2
import pygetwindow as gw
print(gw.__file__)

def find_window(title: str) -> dict | None:
    """
    Finds a window by its title.
    """
    windows = gw.getAllWindows()
    for window in windows:
        if title in window.title:
            return {'left': window.left, 'top': window.top, 'width': window.width, 'height': window.height}
    return None

def capture_window(region: dict) -> np.ndarray:
    """
    Captures a screenshot of the given region.
    """
    with mss.mss() as sct:
        sct_img = sct.grab(region)
        img = np.array(sct_img)
        # Convert from BGRA to BGR
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        return img
