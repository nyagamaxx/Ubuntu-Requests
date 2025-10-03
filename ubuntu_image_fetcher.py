"""
Ubuntu-Inspired Image Fetcher Assignment
----------------------------------------

"I am because we are." - Ubuntu Philosophy

This program demonstrates the spirit of Ubuntu:
- Community: Connecting to the wider internet community to fetch shared resources.
- Respect: Handling errors gracefully, without crashing.
- Sharing: Organizing downloaded images in one place for later appreciation.

Features:
- Fetch single or multiple image URLs.
- Avoids duplicate downloads.
- Uses safe file handling and checks HTTP headers.
"""

import requests
import os
import hashlib
from urllib.parse import urlparse


def fetch_image(url, folder="Fetched_Images"):
    try:
        # Create directory if it doesn't exist
        os.makedirs(folder, exist_ok=True)

        # Fetch the image
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise exception for bad status codes

        # Check content type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:
            filename = "downloaded_image.jpg"

        # Generate hash of content to prevent duplicates
        file_hash = hashlib.md5(response.content).hexdigest()
        filename = f"{file_hash[:8]}_{filename}"

        filepath = os.path.join(folder, filename)

        # Check if file already exists
        if os.path.exists(filepath):
            print(f"⚠ Skipped duplicate: {filename}")
            return

        # Save image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A mindful tool for collecting images from the web\n")

    # Get URL(s) from user
    urls = input("Enter one or more image URLs (separate with spaces): ").split()

    if not urls:
        print("✗ No URLs provided. Please try again.")
        return

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
