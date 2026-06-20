import os
import re
import base64
from io import BytesIO
from PIL import Image

def optimize_svgs():
    directory = "."
    for filename in os.listdir(directory):
        if filename.endswith(".svg"):
            filepath = os.path.join(directory, filename)
            filesize = os.path.getsize(filepath)
            
            # Only process large SVGs (> 1MB)
            if filesize > 1024 * 1024:
                print(f"Processing {filename} ({filesize/1024/1024:.2f} MB)...")
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Find base64 image data
                match = re.search(r'data:image/(png|jpeg|jpg);base64,([a-zA-Z0-9+/=]+)', content)
                if match:
                    img_format = match.group(1)
                    b64_data = match.group(2)
                    
                    try:
                        # Decode and save as WEBP
                        img_data = base64.b64decode(b64_data)
                        img = Image.open(BytesIO(img_data))
                        
                        webp_filename = filename.replace('.svg', '.webp')
                        webp_filepath = os.path.join(directory, webp_filename)
                        
                        img.save(webp_filepath, format="WEBP", quality=85)
                        new_size = os.path.getsize(webp_filepath)
                        print(f" -> Saved {webp_filename} ({new_size/1024/1024:.2f} MB)")
                        
                        # We won't delete the SVG here, we'll do it after checking success
                    except Exception as e:
                        print(f" -> Error processing {filename}: {e}")
                else:
                    print(f" -> No embedded base64 image found in {filename}.")

if __name__ == "__main__":
    optimize_svgs()
