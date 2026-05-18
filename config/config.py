#user input and runtime settings goes here

drive_path = str(input("Enter drive or image path: ")).strip
output_directory = str(input("Enter output directory: ")).strip
#chosen = input("Choose file types (jpg,png,pdf or all): ")
chosen = ["jpg", "png", "pdf"]   # or ["jpg"] or ["pdf"]



block_size = int(input("Block size (default 512): ") or 512)
hash_algo = "none" #input("Hash (none/md5/sha1): ").lower()
deep_scan = "none" #input("Deep scan? (y/n): ").lower() == "y"