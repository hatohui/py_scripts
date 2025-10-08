import fitz  # PyMuPDF
from PIL import Image
import os
import argparse
import io
import sys

def extract_images_from_pdf(pdf_path, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    try:
        pdf = fitz.open(pdf_path)
    except Exception as e:
        print(f"❌ Error opening PDF: {e}")
        sys.exit(1)

    total_images = 0

    for page_index, page in enumerate(pdf, start=1):
        images = page.get_images(full=True)
        print(f"Page {page_index}: Found {len(images)} images")

        for img_index, img in enumerate(images, start=1):
            xref = img[0]
            base_image = pdf.extract_image(xref)
            image_bytes = base_image["image"]

            try:
                image = Image.open(io.BytesIO(image_bytes))
            except Exception as e:
                print(f"⚠️  Skipping image on page {page_index} (load error: {e})")
                continue

            # Convert CMYK or others to RGB for PNG compatibility
            if image.mode not in ("RGB", "RGBA"):
                image = image.convert("RGB")

            png_path = os.path.join(output_dir, f"page{page_index}_img{img_index}.png")

            try:
                image.save(png_path, "PNG", optimize=False)
                total_images += 1
            except Exception as e:
                print(f"⚠️  Failed to save {png_path}: {e}")

    pdf.close()
    print(f"✅ Extracted {total_images} high-quality PNG images to '{output_dir}'.")


def main():
    parser = argparse.ArgumentParser(
        description="Extract all embedded images from a PDF and save them as high-quality PNG files."
    )
    parser.add_argument("src", help="Path to the input PDF file")
    parser.add_argument(
        "-out",
        dest="output_dir",
        default="extracted_images",
        help="Output directory for images (default: extracted_images)",
    )

    args = parser.parse_args()
    extract_images_from_pdf(args.src, args.output_dir)


if __name__ == "__main__":
    main()
