"""Downscales to 599px cause I cba to deal with different sized images for a static site -KM"""

from PIL import Image
import glob

TARGET_HEIGHT = 599

def downscale_jpgs():
    jpg_files = list({f.lower(): f for f in glob.glob("*.jpg") + glob.glob("*.JPG") + glob.glob("*.jpeg") + glob.glob("*.JPEG")}.values())

    if not jpg_files:
        print("No JPG files found in the current directory.")
        return

    print(f"Found {len(jpg_files)} JPG file(s). Processing...\n")

    for filepath in jpg_files:
        with Image.open(filepath) as img:
            orig_width, orig_height = img.size

            if orig_height <= TARGET_HEIGHT:
                print(f"  Skipping {filepath} ({orig_width}x{orig_height}) — already at or below {TARGET_HEIGHT}px height.")
                continue

            scale = TARGET_HEIGHT / orig_height
            new_width = round(orig_width * scale)
            new_size = (new_width, TARGET_HEIGHT)

            resized = img.resize(new_size, Image.LANCZOS)
            resized.save(filepath, quality=95, optimize=True)

            print(f"  {filepath}: {orig_width}x{orig_height} → {new_width}x{TARGET_HEIGHT}")

    print("\nDone!")

if __name__ == "__main__":
    downscale_jpgs()