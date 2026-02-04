from rembg import remove
from PIL import Image
import os
import time


input_folder = 'input_images'
output_folder = 'output_images'


if not os.path.exists(output_folder):
    os.makedirs(output_folder)

print("🚀 Starting AI Image Processing Engine...")
print("-" * 40)


files = os.listdir(input_folder)
total_files = len(files)
processed_count = 0

start_time = time.time()

for file_name in files:

    if file_name.lower().endswith(('.png', '.jpg', '.jpeg')):
        
        print(f"🔄 Processing: {file_name} ...")
        
        
        input_path = os.path.join(input_folder, file_name)
        output_path = os.path.join(output_folder, file_name.split('.')[0] + ".png")
        
        inp_img = Image.open(input_path)
        
        output_img = remove(inp_img)
        output_img.save(output_path)
        
        processed_count += 1
        print(f"✅ Completed: {file_name}")

end_time = time.time()
duration = round(end_time - start_time, 2)

print("-" * 40)
print(f"🎉 SUCCESS! Processed {processed_count} images in {duration} seconds.")
print(f"📂 Check the '{output_folder}' folder.")