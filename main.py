import os


TABLE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
# Pad to ASCII 'a' so the hot loop can index directly by byte value.
RUNS = [None] * 97 + [
    [bytes([letter]) * c for c in range(32)] for letter in range(97, 123)
]


def decode(data):
    """Split counts and extract letters in matching order, even for repeated letters."""
    runs = RUNS
    counts = data.translate(TABLE).split()
    letters = data.translate(None, b"0123456789\n")
    return b"".join([
        runs[letter][c] if c < 32 else runs[letter][1] * c
        for letter, c in zip(letters, map(int, counts))
    ]) + b"\n"


def main():
    input_dir = os.getenv("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    fd = os.open(os.path.join(input_dir, name), os.O_RDONLY)
    try:
        # At most 100,000 pairs of one letter and up to seven digits, plus LF.
        data = os.read(fd, 800_001)
        while chunk := os.read(fd, 800_001):
            data += chunk
    finally:
        os.close(fd)
    result = decode(data)

    path = os.path.join(output_dir, name[:-3] + ".out")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        written = os.write(fd, result)
        while written < len(result):
            written += os.write(fd, memoryview(result)[written:])
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
