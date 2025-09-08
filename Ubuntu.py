import requests
import os
from urllib.parse import urlparse
import uuid
import hashlib

def safe_filename(url, content):
    """
    Generate a safe, unique filename.
    - Uses the basename from the URL if present
    - Otherwise, generates one from hash of the content
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename or "." not in filename:
        # Guess extension from Content-Type
        ext = ".jpg"
        content_type = response.headers.get("Content-Type", "").lower()
        if "png" in content_type:
            ext = ".png"
        elif "gif" in content_type:
            ext = ".gif"
        elif "jpeg" in content_type or "jpg" in content_type:
            ext = ".jpg"
        elif "webp" in content_type:
            ext = ".webp"

        # Fallback: unique hash-based filename
        file_hash = hashlib.sha256(content).hexdigest()[:12]
        filename = f"image_{file_hash}{ext}"

    return filename


def fetch_images(urls):
    """Fetch multiple images while respecting safety and avoiding duplicates."""
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    seen_hashes = set()  # Keep track of downloaded files

    for url in urls:
        url = url.strip()
        if not url:
            continue

        try:
            # Respect: identify ourselves politely
            headers = {"User-Agent": "UbuntuImageFetcher/1.0 (+Community Respect)"}
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            # Precaution: check if response is actually an image
            content_type = response.headers.get("Content-Type", "").lower()
            if not content_type.startswith("image/"):
                print(f"✗ Skipping {url} (not an image, Content-Type: {content_type})")
                continue

            # Prevent duplicate downloads
            file_hash = hashlib.sha256(response.content).hexdigest()
            if file_hash in seen_hashes:
                print(f"✗ Skipping {url} (duplicate image detected)")
                continue
            seen_hashes.add(file_hash)

            # Safe filename
            filename = safe_filename(url, response.content)
            filepath = os.path.join(save_dir, filename)

            # Save image
            with open(filepath, "wb") as f:
                f.write(response.content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Saved to {filepath}")

        except requests.exceptions.HTTPError as e:
            print(f"✗ HTTP error for {url}: {e}")
        except requests.exceptions.Timeout:
            print(f"✗ Timeout while fetching {url}")
        except requests.exceptions.ConnectionError:
            print(f"✗ Connection failed for {url}")
        except Exception as e:
            print(f"✗ Unexpected error for {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    print("Please enter image URLs separated by commas:")

    url_input = input("> ")
    urls = url_input.split(",")

    fetch_images(urls)
    print("\nCommunity enriched. Respect preserved. Work complete.")


if __name__ == "__main__":
    main()
