"""First-to-Pass Even-Square Sum.

Read the single line of integers from the one file in the input
directory and write the sum of the squares of its even integers
to the matching file in the output directory.

Parity is read from each integer's last digit, so no big integer is
built for odd values; even values are squared with Python's exact
integers (inputs may have up to 1,000 digits).
"""

import os


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(os.listdir(input_dir))
    in_files = [n for n in names if n.endswith(".in")] or names
    in_name = in_files[0]
    in_path = os.path.join(input_dir, in_name)

    with open(in_path, "rb") as f:
        data = f.read()

    total = 0
    for token in data.split():
        if token[-1:] in (b"0", b"2", b"4", b"6", b"8"):
            value = int(token)
            total += value * value

    stem = in_name[:-3] if in_name.endswith(".in") else in_name
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, stem + ".out")
    with open(out_path, "w") as f:
        f.write(str(total) + "\n")


if __name__ == "__main__":
    main()
