import requests
import hashlib
import os
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get multiple URLs from user
    urls = input("Please enter image URLs (separated by commas): ").split(",")
    urls = [u.strip() for u in urls if u.strip()]
    
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Track downloaded file hashes to avoid duplicates
        downloaded_hashes = set()
    
        for url in urls:        
            try:
                print(f"\nFetching: {url}")
                response = requests.get(url, timeout=10, stream=True)
                response.raise_for_status() 

                # 1. Implementing precautions taken when downloading from unknown sources
                content_type = response.headers.get("Content-Type", "")
                if not content_type.startswith("image/"):
                    print("✗ Skipped (not an image)")
                continue
                
                content_length = response.headers.get("Content-Length")
                if content_length and int(content_length) > 10_000_000:  # Limit 10 MB
                    print("✗ Skipped (file too large)")
                continue

                # 2. Extract filename or generate one
                parsed_url = urlparse(url)
                filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
                filepath = os.path.join("Fetched_Images", filename)

                # 3. Prevent downloading duplicate images
                file_bytes = response.content
                file_hash = hashlib.md5(file_bytes).hexdigest()
                if file_hash in downloaded_hashes:
                    print("✗ Skipped (duplicate image detected)")
                continue
                downloaded_hashes.add(file_hash)

                # 4. Save image safely
                with open(filepath, 'wb') as f:
                    f.write(file_bytes)

                print(f"✓ Successfully fetched: {filename}")
                print(f"✓ Image saved to {filepath}")
                print("✓ Connection strengthened. Community enriched.")

            except requests.exceptions.RequestException as e:
                print(f"✗ Connection error: {e}")
    except Exception as e:
            print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()
        