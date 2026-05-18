#here comes the recovery logic

def recover_file(ft, initial_data, filed, block_size, output_path):
    with open(output_path, "wb") as out:
        out.write(initial_data)
        
        if ft.has_end:
            while True:
                chunk = filed.read(block_size)
                if not chunk:
                    break
                
                end = chunk.find(ft.end)
                if end != -1:
                    out.write(chunk[:end + len(ft.end)])
                    break
                out.write(chunk)
                
                
""" 

Why?

This answers “how do we rebuild a file once found?”

Scanner doesn’t write files

Recovery doesn’t scan

This separation is critical for fragmented recovery later.

"""