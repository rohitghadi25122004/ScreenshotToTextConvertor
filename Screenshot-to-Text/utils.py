import cv2
import os

def preprocessimg(inputpath, outpath=None):
    if outpath is None:
        output_dir = "output"
    else:
        output_dir = os.path.dirname(outpath)
    
    # Create output directory if it doesn't exist
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    
    # If no full path provided, use default filename
    if outpath is None:
        outpath = os.path.join(output_dir, "processed.png")
    
    img=cv2.imread(inputpath)
    if img is None:
        raise ValueError(f"Failed to load image from: {inputpath}")
    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    _,thresh=cv2.threshold(gray,150,255,cv2.THRESH_BINARY)
    success = cv2.imwrite(outpath,thresh)
    if not success:
        raise RuntimeError(f"Failed to write image to: {outpath}")
    return outpath

if __name__ == "__main__":
    result=preprocessimg("output/screen.png")
    print(f"Processed image saved as: {result}")
