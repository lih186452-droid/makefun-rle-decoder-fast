import os


ALPHABET = b"abcdefghijklmnopqrstuvwxyz"
COUNT_TABLE = bytes.maketrans(ALPHABET, b" " * len(ALPHABET))
CACHE_LIMIT = 32
# Up to 100,000 pairs of one letter and seven digits, plus LF.
READ_SIZE = 800_001


def build_runs():
    # Pad the table so each ASCII letter indexes its own row directly.
    rows = [None] * ord("a")
    for letter in ALPHABET:
        unit = bytes([letter])
        rows.append([unit * count for count in range(CACHE_LIMIT)])
    return rows


RUNS = build_runs()


def decode(data):
    # Separate the two streams so adjacent equal letters keep distinct counts.
    counts = data.translate(COUNT_TABLE).split()
    letters = data.translate(None, b"0123456789\n")
    runs = RUNS
    parts = [
        runs[letter][count] if count < CACHE_LIMIT else runs[letter][1] * count
        for letter, count in zip(letters, map(int, counts))
    ]
    # Include LF in the join to avoid copying the expanded output again.
    parts.append(b"\n")
    return b"".join(parts)


def read_input(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        chunks = []
        while chunk := os.read(fd, READ_SIZE):
            chunks.append(chunk)
        return b"".join(chunks)
    finally:
        os.close(fd)


def write_output(path, data):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        # Retry partial writes without copying the unwritten bytes.
        remaining = memoryview(data)
        while remaining:
            written = os.write(fd, remaining)
            if not written:
                raise OSError("Write made no progress")
            remaining = remaining[written:]
    finally:
        os.close(fd)


def main():
    input_dir = os.getenv("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    (name,) = os.listdir(input_dir)
    output_name = os.path.splitext(name)[0] + ".out"
    data = read_input(os.path.join(input_dir, name))
    write_output(os.path.join(output_dir, output_name), decode(data))


if __name__ == "__main__":
    main()
