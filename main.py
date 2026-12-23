import os


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    names.sort()
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    total = 0
    parse = int
    for token in data.split():
        # The last decimal digit decides parity; odd tokens never get parsed,
        # which keeps huge odd integers cheap.
        if not token[-1] & 1:
            value = parse(token)
            total += value * value
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join("/output", out_name), "wb") as f:
        f.write(str(total).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
