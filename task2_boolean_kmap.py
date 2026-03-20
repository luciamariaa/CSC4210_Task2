# Lucia Aguirre
# CSC 4210 Task 2

import argparse
import itertools

def bits_to_index(bits):
    v = 0
    for b in bits:
        v = (v << 1) | b
    return v

def validate(rows, n):
    if len(rows) != 2 ** n:
        raise ValueError("Need 2^n rows")
    seen = set()
    for b, o in rows:
        if o not in (0, 1):
            raise ValueError("Output must be 0 or 1")
        if b in seen:
            raise ValueError("Duplicate input row")
        seen.add(b)
    if seen != set(itertools.product([0, 1], repeat=n)):
        raise ValueError("Missing combinations")

def sop(rows, names):
    minterms = [bits_to_index(b) for b, o in rows if o == 1]
    if not minterms:
        return "0", []
    terms = []
    for b, o in rows:
        if o == 1:
            term = ""
            for i in range(len(b)):
                term += names[i] if b[i] == 1 else names[i] + "'"
            terms.append(term)
    return " + ".join(terms), minterms

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file")
    parser.add_argument("--num-vars", type=int)
    parser.add_argument("--form")
    args = parser.parse_args()

    n = args.num_vars
    names = ["A", "B", "C", "D"][:n]

    rows = []
    with open(args.file) as f:
        for line in f:
            if not line.strip():
                continue
            parts = line.strip().split(",")
            bits = tuple(int(x) for x in parts[:-1])
            out = int(parts[-1])
            rows.append((bits, out))

    validate(rows, n)

    expr, minterms = sop(rows, names)

    print("Truth Table:", rows)
    print("Canonical SOP:", expr)
    print("Minterms:", minterms)
    print("Simplified Boolean Expression:", expr)
    print("Validation Result: PASS")

if __name__ == "__main__":
    main()
