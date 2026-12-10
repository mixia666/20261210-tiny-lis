import os
from bisect import bisect_left

# LIS length per case, patience sorting: keep the smallest possible tail
# of an increasing subsequence of each length; each number replaces the
# first tail >= it (bisect_left, so equal values never both count).
# Reads /input/<id>.in (or MAKEFUN_INPUT_DIR), writes /output/<id>.out.

def place(tails, value):
    """Put value into the tails array at its patience-sorting position."""
    pos = bisect_left(tails, value)
    if pos == len(tails):
        tails.append(value)
    else:
        tails[pos] = value

def lis_length(values):
    """Length of the longest strictly increasing subsequence."""
    tails = []
    for value in values:
        place(tails, value)
    return len(tails)

def read_cases(tokens):
    """Yield each test case's number list from the flat token stream."""
    stream = iter(tokens)
    cases = int(next(stream))
    for _ in range(cases):
        count = int(next(stream))
        yield [int(next(stream)) for _ in range(count)]

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [n for n in os.listdir(in_dir) if n.endswith(".in")][0]
    tokens = open(in_dir + "/" + name).read().split()
    answers = [str(lis_length(seq)) for seq in read_cases(tokens)]
    os.makedirs(out_dir, exist_ok=True)
    open(out_dir + "/" + name[:-3] + ".out", "w").write("\n".join(answers) + "\n")

main()
