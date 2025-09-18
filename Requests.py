import requests
import os
from pathlib import Path

# Create directory for images
save_dir = Path("Fetched_Images")
save_dir.mkdir(exist_ok=True)

# Prompt user for multiple URLs
urls = input("Enter image URLs separated by spaces: ").split()

for url in urls:
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"⚠️ Skipping non-image file: {url}")
            continue

        filename = url.split("/")[-1] or "downloaded_image"
        save_path = save_dir / filename

        # Prevent duplicates by renaming
        counter = 1
        while save_path.exists():
            filename = f"{save_path.stem}_{counter}{save_path.suffix}"
            save_path = save_dir / filename
            counter += 1

        with open(save_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Saved: {save_path}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to fetch {url}: {e}")
