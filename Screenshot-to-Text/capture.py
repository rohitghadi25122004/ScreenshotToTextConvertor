import mss 
import mss.tools
import os

def cap_ss(op=None):
    if op is None:
        # Use provided output directory or create default
        output_dir = "output"
    else:
        output_dir = os.path.dirname(op)
    
    # Create output directory if it doesn't exist
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    
    # If no full path provided, use default filename
    if op is None:
        op = os.path.join(output_dir, "screen.png")
    
    with mss.mss() as sct:
        monitor=sct.monitors[1]
        img=sct.grab(monitor)
        mss.tools.to_png(img.rgb,img.size,output=op)
    return op

if __name__ == "__main__":
    result = cap_ss()
    print(f"Screenshot saved as: {result}")