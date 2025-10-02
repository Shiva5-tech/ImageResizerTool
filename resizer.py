import os
from PIL import Image

def resize_images(input_folder, output_folder, size=(800, 600), format="JPEG"):
    # Create output folder if not exists
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Loop through all files in input folder
    for filename in os.listdir(input_folder):
        if filename.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif")):
            img_path = os.path.join(input_folder, filename)
            try:
                with Image.open(img_path) as img:
                    # Resize image
                    resized_img = img.resize(size)
                    
                    # Prepare output file path
                    new_filename = os.path.splitext(filename)[0] + f".{format.lower()}"
                    save_path = os.path.join(output_folder, new_filename)
                    
                    # Save in chosen format
                    resized_img.save(save_path, format=format)
                    print(f"✅ Saved: {save_path}")
            except Exception as e:
                print(f"❌ Failed to process {filename}: {e}")

if __name__ == "__main__":
    input_folder = r"C:\Users\chinn\OneDrive\shiva\Python Developer\Task 7\ImageResizerTool\input_images"
    output_folder = r"C:\Users\chinn\OneDrive\shiva\Python Developer\Task 7\ImageResizerTool\resized_images"
    resize_images(input_folder, output_folder, size=(500, 500), format="PNG")