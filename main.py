# Fast Run-Length Decoder in Python 3.13
import os

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    if data.endswith(b"\n"):
        data = data[:-1]
    to_space = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
    counts = data.translate(to_space).split()
    letters = data.translate(None, b"0123456789")
    parts = [bytes((ch,)) * int(c) for ch, c in zip(letters, counts)]
    out = b"".join(parts) + b"\n"
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(out)

# Entry point
main()
