#rAW scaling and overlap handling
def scan_drive(filed, file_types, block_size, on_found):
    overlap = max(len(ft.start) for ft in file_types)
    buffer = b""
    offset = 0
    
    while True:
        chunk = filed.read(block_size)
        if not chunk:
            break
        
        buffer += chunk
        
        for ft in file_types:
            pos = buffer.find(ft.start)
            if pos != -1:
                #recover_callback(ft, buffer[pos:], filed)
                abs_offset = offset * block_size + pos
                on_found(ft, buffer[pos:], abs_offset, filed)


        buffer = buffer[-overlap:]
        offset += 1
        
""" 
Why?

This answers “how do we scan raw bytes?”

No file writing

No hashing

No validation

Only detection

This is what enables:
✔ overlapping signatures
✔ performance tuning
✔ later multi-threading


"""