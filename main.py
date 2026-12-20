import os
import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

def compute_even_square_sum(line: str) -> int:
    """Return the sum of squares of all even integers in a whitespace-separated line."""
    tokens = line.split()
    if not tokens:
        return 0
    return sum(value * value for value in map(int, tokens) if (value & 1) == 0)


def write_output_file(result_text: str) -> None:
    """Write result to $MAKEFUN_OUTPUT_DIR/entry.txt when set, else /output/entry.txt."""
    env_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        out_path = os.path.join(env_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(result_text)
        return

    fallback_dir = "/output"
    try:
        os.makedirs(fallback_dir, exist_ok=True)
        out_path = os.path.join(fallback_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(result_text)
    except OSError:
        pass


def main() -> None:
    line = sys.stdin.readline()
    result = compute_even_square_sum(line)
    result_text = f"{result}\n"
    sys.stdout.write(result_text)
    write_output_file(result_text)


if __name__ == "__main__":
    main()
