import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(here, "robot_sourdough_optimized.png")
output_path = "/output/entry.png"

if not os.path.isfile(input_path):
    raise FileNotFoundError("Missing optimized input image: " + input_path)

os.makedirs("/output", exist_ok=True)
shutil.copyfile(input_path, output_path)