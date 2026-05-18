#false-positive detection

def validate_jpg(path):
    with open(path, "rb") as f:
        return f.read(2) == b"\xff\xd8"

def validate_png(path):
    with open(path, "rb") as f:
        return f.read(8) == b"\x89PNG\r\n\x1a\n"


def validate_pdf(path):
    with open(path, "rb") as f:
        return b"%PDF" in f.read(1024)
    
   
""" 
You can later attach these to FileType if you want:

FileType(..., validator=validate_png)

Not required yet — just future-ready.

"""    



"""Why?

Validation is format-specific

Optional

Pluggable per FileType

Later you’ll add:

PNG chunk validation

PDF structure checks

entropy checks"""