class filetype:
    def __init__(self, name, start, end, extention, has_end=True):
        self.name = name
        self.start = start
        self.end = end
        self.extention = extention
        self.has_end = has_end
        
FILE_TYPES = {
    "jpg" : filetype("jpg", b"\xff\xd8\xff",b"\xff\xd9", ".jpg" ),
    "png" : filetype("png", b"\x89PNG\r\n\x1a\n",b"IEND\xae\x42\x60\x82", ".png" ),
    "pdf" : filetype("pdf", b"%PDF", b"%%EOF", ".pdf")
}