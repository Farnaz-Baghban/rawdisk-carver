import hashlib

def compute_hash(path, algo):
    if algo == "none":
        return None

    h = hashlib.new(algo)
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(4096), b""):
            h.update(b)

    return h.hexdigest()