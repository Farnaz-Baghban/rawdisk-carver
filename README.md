# ByteCarver

ByteCarver is a modular raw-disk file carver written in Python. It scans raw disk images (or physical drives) and attempts to recover files by detecting known **magic bytes / file signatures** and reconstructing the matching byte ranges.

## Supported formats
- JPEG
- PNG
- PDF

## Features
- Raw byte/block scanning
- Signature-based file detection
- Automatic file reconstruction and export
- Optional hashing for recovered files (MD5/SHA1)
- Modular, extensible architecture

## Architecture
- **scanner**: scans the input and detects file signatures
- **recovery**: reconstructs and writes recovered files to disk
- **validators**: reduces false positives using basic validation checks
- **hashing**: computes hashes for recovered files (optional)

## Project layout
rawdisk-carver/
├── carver/
│   ├── scanner.py
│   ├── recovery.py
│   ├── validators.py
│   ├── hashing.py
│   └── filesystem.py
├── cli/
│   └── main.py
├── config/
├── experiments/
└── README.md

## Future work
Fragmented file recovery
Multi-threaded scanning for faster performance
More file signatures and validators
Filesystem-aware carving (where applicable)


