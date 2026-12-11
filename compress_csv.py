
import gzip
import shutil
import os

input_file = "all_data/all_events.csv"
output_file = "all_data/all_events.csv.gz"

with open(input_file, "rb") as f_in:
    with gzip.open(output_file, "wb") as f_out:
        shutil.copyfileobj(f_in, f_out)

original_size = os.path.getsize(input_file) / (1024**2)
compressed_size = os.path.getsize(output_file) / (1024**2)

print(f"Original size: {original_size:.2f} MB")
print(f"Compressed size: {compressed_size:.2f} MB")
print(f"Space saved: {original_size - compressed_size:.2f} MB")
