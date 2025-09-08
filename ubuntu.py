"""
Ubuntu Image Fetcher
====================
"I am because we are" - Ubuntu philosophy

This program connects to the global community of the internet,
respectfully fetches shared image resources, and organizes them 
for later appreciation.
"""

import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    """
    Fetches an image from the provided URL and saves it into the Fetched_Images directory.
    Handles errors gracefully and prevents duplicates by checking file hash.
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image with a timeout for safety
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises error for bad status codes (4xx, 5xx)

        # Check if the response is actually an image
        if "image" not in response.headers.get("Content-Type", ""):
            print("✗ The provided URL does not appear to be an image.")
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If filename is missing, generate one
        if not filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicate downloads by checking file hash
        file_hash = hashlib.md5(response.content).hexdigest()
        for existing_file in os.listdir("Fetched_Images"):
            with open(os.path.join("Fetched_Images", existing_file), "rb") as f:
                if hashlib.md5(f.read()).hexdigest() == file_hash:
                    print(f"⚠ Duplicate detected: {filename} already exists as {existing_file}")
                    return

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Allow user to input multiple URLs separated by commas
    urls = input("Please enter image URL(s), separated by commas: ").split(",")

    for url in urls:
        fetch_image(url.strip())

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
