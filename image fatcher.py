import os
import requests
from urllib.parse import urlparse
import sys

def fetch_image():
    # Prompt user for image URL
    url = input("Enter the image URL: ").strip()
    
    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch image from URL
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # Check for HTTP errors

        # Extract filename from URL, or generate one if missing
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  
            filename = "downloaded_image.jpg"

        save_path = os.path.join(save_dir, filename)

        # Save the image in binary mode
        with open(save_path, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f"✅ Image successfully fetched and saved as: {save_path}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL format. Please include http:// or https://")
    except requests.exceptions.ConnectionError:
        print("❌ Failed to connect. Please check your internet connection or the URL.")
    except requests.exceptions.Timeout:
        print("❌ The request timed out. Try again later.")
    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except Exception as err:
        print(f"❌ An unexpected error occurred: {err}")

if __name__ == "__main__":
    fetch_image()
