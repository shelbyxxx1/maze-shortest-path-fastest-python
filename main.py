import os

# Translate table: wall ('#') and row separator ('\n') become 1 (blocked),
# every open cell becomes 0. The newline column then acts as a wall border
# on both sides, so neighbor indices never wrap around a row edge.
_BLOCKED = bytes(1 if i in (10, 35) else 0 for i in range(256))


def solve(chunk):
    """Fewest 4-directional moves from S to E in one maze, or -1."""
    nl = chunk.find(b"\n")
    stride = (len(chunk) if nl < 0 else nl) + 1
    # Pad one wall row above and below; left/right are guarded by the
    # newline column. Indices in chunk already use this stride.
    grid = b"#" * stride + chunk + b"#" * stride
    start = chunk.find(b"S") + stride
    goal = chunk.find(b"E") + stride

    # Two visited maps (one per search side), walls pre-marked.
    seen_a = bytearray(grid.translate(_BLOCKED))
    seen_b = bytearray(seen_a)
    seen_a[start] = 1
    seen_b[goal] = 1
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0

    while front_a and front_b:
        # Always expand the smaller frontier; swap sides to keep one loop.
        if len(front_a) > len(front_b):
            front_a, front_b = front_b, front_a
            seen_a, seen_b = seen_b, seen_a
            dist_a, dist_b = dist_b, dist_a
        nxt = []
        append = nxt.append
        seen = seen_a
        other = seen_b
        row_step = stride
        meet = dist_a + dist_b + 1
        for pos in front_a:
            n = pos - 1
            if not seen[n]:
                if other[n]:
                    return meet
                seen[n] = 1
                append(n)
            n = pos + 1
            if not seen[n]:
                if other[n]:
                    return meet
                seen[n] = 1
                append(n)
            n = pos - row_step
            if not seen[n]:
                if other[n]:
                    return meet
                seen[n] = 1
                append(n)
            n = pos + row_step
            if not seen[n]:
                if other[n]:
                    return meet
                seen[n] = 1
                append(n)
        front_a = nxt
        dist_a += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = [str(solve(chunk)) for chunk in data.strip(b"\n").split(b"\n\n")]
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
