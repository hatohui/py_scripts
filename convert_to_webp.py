from PIL import Image
import os
import sys

def convert_to_webp(input_path, output_path=None, quality=80):
    """
    Converts an image to WebP format.

    Args:
        input_path (str): Path to the input image.
        output_path (str, optional): Path for the output WebP image. 
                                     Defaults to same as input with .webp extension.
        quality (int): Quality of WebP image (0–100). Default = 80.
    """
    try:
        # Open image
        with Image.open(input_path) as img:
            if img.mode in ("RGBA", "P", "LA"):
                img = img.convert("RGBA")
            else:
                img = img.convert("RGB")

            # Set output path
            if output_path is None:
                base, _ = os.path.splitext(input_path)
                output_path = base + ".webp"

            # Save as WebP
            img.save(output_path, "WEBP", quality=quality)
            print(f"✅ Converted: {input_path} -> {output_path}")

    except Exception as e:
        print(f"❌ Failed to convert {input_path}: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python convert_to_webp.py <image_path or folder> [quality]")
        sys.exit(1)

    path = sys.argv[1]
    quality = int(sys.argv[2]) if len(sys.argv) > 2 else 80

    if os.path.isdir(path):
        # Convert all images in folder
        for file in os.listdir(path):
            full_path = os.path.join(path, file)
            if os.path.isfile(full_path):
                convert_to_webp(full_path, quality=quality)
    else:
        # Convert single file
        convert_to_webp(path, quality=quality)
