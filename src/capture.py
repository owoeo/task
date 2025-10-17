import mss
import numpy as np
import cv2
import pywinctl as pwc

def find_window(title: str) -> dict | None:
    """
    Finds a window by its title.
    """
    windows = pwc.getWindowsWithTitle(title)
    if windows:
        win = windows[0]
        return {'left': win.left, 'top': win.top, 'width': win.width, 'height': win.height}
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
