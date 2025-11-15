import pytesseract as pt
from PIL import Image
import os
from datetime import datetime

# Point to Tesseract installation
pt.pytesseract.pytesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def extract_text(imgpath, output_txt=None):
    if not os.path.exists(imgpath):
        raise FileNotFoundError(f"The image path {imgpath} does not exist.")
    
    if output_txt is None:
        output_dir = "output"
    else:
        output_dir = os.path.dirname(output_txt)
    
    # Create output directory if it doesn't exist
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    
    # If no full path provided, use default filename
    if output_txt is None:
        output_txt = os.path.join(output_dir, "extracted_text.txt")
    
    text = pt.image_to_string(Image.open(imgpath)).strip()
    
    # Append text to file with timestamp
    with open(output_txt, "a") as f:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"\n--- Extracted at {timestamp} ---\n")
        f.write(text)
        f.write("\n")
    
    return text

if __name__=="__main__":
    img_path="output/processed.png"
    try:
        extracted_text=extract_text(img_path)
        print("Extracted Text:")
        print(extracted_text)
        print(f"Text saved to: output/extracted_text.txt")
    except FileNotFoundError as e:
        print(e)
