import easyocr
import pyautogui

reader = easyocr.Reader(['en'])

def click_text(image_path, target_text):

    results = reader.readtext(image_path)

    for item in results:

        bbox = item[0]
        text = item[1]

        if target_text.lower() in text.lower():

            x = int((bbox[0][0] + bbox[2][0]) / 2)
            y = int((bbox[0][1] + bbox[2][1]) / 2)

            pyautogui.click(x, y)

            print(f"Clicked on: {text}")

            return True

    print("Text not found")

    return False