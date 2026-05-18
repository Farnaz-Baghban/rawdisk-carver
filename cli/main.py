#orchestration (the glue)
from config import *
from signatures import FILE_TYPES
from filesystem import get_block_size
from scanner import scan_drive
from recovery import recover_file
from hashing import compute_hash
import os


os.makedirs(output_directory, exist_ok=True)
filed = open(drive_path, "rb")


active_types = [FILE_TYPES[t] for t in chosen]
recovered = 0

def on_file_found(ft, data, offset, filed):
    global recovered
    #filename = f"{output_directory}/{recovered}{ft.extension}"
    filename = f"{output_directory}/{ft.name}_{recovered}{ft.extension}" #This avoids collisions when carving mixed formats.
    print(f"[+] Found {ft.name.upper()} at {hex(offset)}")

    recover_file(ft, data, filed, block_size, filename)

    if hash_algo != "none":
        print("Hash:", compute_hash(filename, hash_algo))

    recovered += 1


scan_drive(filed, active_types, block_size, on_file_found)

filed.close()
print(f"[✓] Recovery complete. Files recovered: {recovered}")



"""filed = open(drive_path, "rb")

active_types = FILE_TYPES.values() if chosen == "all" \
    else [FILE_TYPES[x] for x in chosen.split(",")]

block_size = get_block_size(cluster_size=None, deep_scan=deep_scan)

def recovery_callback(ft, data, filed):
    path = f"{output_dir}/{ft.name}_{id(data)}{ft.extension}"
    recover_file(ft, data, filed, block_size, path)

    if hash_algo != "none":
        print(compute_hash(path, hash_algo))

scan_drive(filed, active_types, block_size, recovery_callback)
filed.close()"""


"""main.py decides what happens and in what order

No low-level logic here

Easy to read

Easy to test modules independently"""