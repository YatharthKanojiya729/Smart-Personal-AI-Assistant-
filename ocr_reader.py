import easyocr

reader = easyocr.Reader(['en'])

def read_screen_text(image_path="screen.png"):

    results = reader.readtext(image_path)

    detected_text = []

    for item in results:

        text = item[1]

        detected_text.append(text)

    return detected_text