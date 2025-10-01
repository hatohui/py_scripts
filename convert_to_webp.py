from PIL import Image
import os
import sys

def convert_to_webp(input_path, output_path=None, quality=80, max_width=None, max_height=None):
    """
    Converts an image to WebP format, strips metadata, and optionally scales it down.

    Args:
      input_path (str): Path to the input image.
      output_path (str, optional): Path for the output WebP image.
                     Defaults to same as input with .webp extension.
      quality (int): Quality of WebP image (0–100). Default = 80.
      max_width (int, optional): Maximum width of the output image.
      max_height (int, optional): Maximum height of the output image.
    """
    try:
        # Open image
        with Image.open(input_path) as img:
            # Normalize mode (keep alpha when present)
            if img.mode in ("RGBA", "P", "LA"):
                img = img.convert("RGBA")
            else:
                img = img.convert("RGB")

            # Resize if scaling is requested
            if max_width or max_height:
                # Use thumbnail to preserve aspect ratio
                img.thumbnail((max_width or img.width, max_height or img.height))

            # Create a new image (clears metadata)
            clean = Image.new(img.mode, img.size)
            if img.mode == "RGBA":
                clean.paste(img, (0, 0), img)  # preserve alpha
            else:
                clean.paste(img, (0, 0))

            # Set output path
            if output_path is None:
                base, _ = os.path.splitext(input_path)
                output_path = base + ".webp"

            # Save as WebP
            clean.save(output_path, "WEBP", quality=quality)
            print(f"✅ Converted: {input_path} -> {output_path} "
                  f"(size: {img.size}, quality: {quality})")

    except Exception as e:
        print(f"❌ Failed to convert {input_path}: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python convert_to_webp.py <image_path or folder> [quality] [max_width] [max_height]")
        sys.exit(1)

    path = sys.argv[1]
    quality = int(sys.argv[2]) if len(sys.argv) > 2 else 80
    max_width = int(sys.argv[3]) if len(sys.argv) > 3 else None
    max_height = int(sys.argv[4]) if len(sys.argv) > 4 else None

    if os.path.isdir(path):
        for file in os.listdir(path):
            full_path = os.path.join(path, file)
            if os.path.isfile(full_path):
                convert_to_webp(full_path, quality=quality,
                                max_width=max_width, max_height=max_height)
    else:
        convert_to_webp(path, quality=quality,
                        max_width=max_width, max_height=max_height)
