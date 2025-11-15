"""
Main orchestrator for Screenshot-to-Text pipeline
- Creates a timestamped folder for each run (sstotxt_YYYY-MM-DD_HH-MM-SS)
- Captures screenshot
- Preprocesses image (grayscale, threshold)
- Extracts text via OCR
- Stores all outputs in the timestamped folder
"""

import os
import sys
from datetime import datetime
from capture import cap_ss
from utils import preprocessimg
from ocr import extract_text

def main():
    print("=" * 60)
    print("Screenshot-to-Text Pipeline")
    print("=" * 60)
    
    # Create timestamped folder inside output/ directory
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    output_base = "output"
    output_dir = os.path.join(output_base, f"sstotxt_{timestamp}")
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"\nOutput folder: {output_dir}")
    
    try:
        # Step 1: Capture screenshot
        print("\n[1/3] Capturing screenshot...")
        screenshot_path = cap_ss(os.path.join(output_dir, "screen.png"))
        print(f"✓ Screenshot saved: {screenshot_path}")
        
        # Step 2: Preprocess image
        print("\n[2/3] Preprocessing image (grayscale + threshold)...")
        processed_path = preprocessimg(screenshot_path, os.path.join(output_dir, "processed.png"))
        print(f"✓ Processed image saved: {processed_path}")
        
        # Step 3: Extract text via OCR
        print("\n[3/3] Extracting text via OCR...")
        extracted_text = extract_text(processed_path, os.path.join(output_dir, "extracted_text.txt"))
        print(f"✓ Text extraction complete")
        
        # Print extracted text
        print("\n" + "=" * 60)
        print("EXTRACTED TEXT:")
        print("=" * 60)
        print(extracted_text if extracted_text else "(No text found)")
        print("=" * 60)
        
        # Summary
        print(f"\n✓ All files saved in '{output_dir}/' folder:")
        print(f"  - screen.png (original screenshot)")
        print(f"  - processed.png (processed image)")
        print(f"  - extracted_text.txt (extracted text)")
        print(f"\nRun again to create a new timestamped folder with new results!")
        
    except Exception as e:
        print(f"\n✗ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())

    main()