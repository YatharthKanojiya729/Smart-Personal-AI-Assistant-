import mss
from PIL import Image

def capture_screen():

    with mss.mss() as sct:

        screenshot = sct.grab(sct.monitors[1])

        img = Image.frombytes(
            "RGB",
            screenshot.size,
            screenshot.rgb
        )

        img.save("screen.png")

        print("Screen captured")