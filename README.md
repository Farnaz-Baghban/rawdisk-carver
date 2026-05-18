ByteCarver
A simple raw disk file carver written in Python.

The tool scans raw disk images or drives and reconstructs files based on known file signatures.

Supported formats:

JPEG
PNG
PDF
Features
Raw byte scanning
Signature based detection
Automatic file reconstruction
Optional hashing (MD5/SHA1)
Modular architecture
Architecture
scanner → detects file signatures

recovery → rebuilds files

validators → prevents false positives

hashing → computes hashes

Usage
python cli/main.py

Then enter:

drive path
output directory
block size
Future Work
fragmented file recovery
multi-threaded scanning
more file signatures
filesystem awareness
