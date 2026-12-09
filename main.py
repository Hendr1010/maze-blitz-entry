import os
import sys

_TR = bytes.maketrans(b".SE#", b"\x01\x01\x01\x00")


def _solve_one(grid, w, n, s, e):
    # Grid doubles as the visited-state map: 0 wall, 1 open, 2 seen
    # from S, 3 seen from E. One bytearray lookup per neighbour
    # decides wall / unvisited / own side / other side; the distance
    # list is read only on the rare meeting neighbour. Expansion is
    # inlined (no per-level call) and keeps the two sides' levels
    # within one of each other, expanding the smaller frontier on a
    # tie, so the first level that meets the other side holds the
    # shortest path; unreachable mazes with a small pocket on one
    # side stop after only that pocket's depth instead of flooding
    # the rest.
    g = grid
    dist = [0] * n
    g[s] = 2
    g[e] = 3
    fs = [s]
    fe = [e]
    ls = 0
    le = 0
    while fs and fe:
        if ls < le or (ls == le and len(fs) <= len(fe)):
            nxt = []
            ap = nxt.append
            d = ls + 1
            best = -1
            for u in fs:
                v = u - 1
                cv = g[v]
                if cv == 1:
                    g[v] = 2
                    dist[v] = d
                    ap(v)
                elif cv == 3:
                    tot = d + dist[v]
                    if best == -1 or tot < best:
                        best = tot
                v = u + 1
                cv = g[v]
                if cv == 1:
                    g[v] = 2
                    dist[v] = d
                    ap(v)
                elif cv == 3:
                    tot = d + dist[v]
                    if best == -1 or tot < best:
                        best = tot
                v = u - w
                cv = g[v]
                if cv == 1:
                    g[v] = 2
                    dist[v] = d
                    ap(v)
                elif cv == 3:
                    tot = d + dist[v]
                    if best == -1 or tot < best:
                        best = tot
                v = u + w
                cv = g[v]
                if cv == 1:
                    g[v] = 2
                    dist[v] = d
                    ap(v)
                elif cv == 3:
                    tot = d + dist[v]
                    if best == -1 or tot < best:
                        best = tot
                if best == d:
                    break
            if best != -1:
                return best
            fs = nxt
            ls += 1
        else:
            nxt = []
            ap = nxt.append
            d = le + 1
            best = -1
            for u in fe:
                v = u - 1
                cv = g[v]
                if cv == 1:
                    g[v] = 3
                    dist[v] = d
                    ap(v)
                elif cv == 2:
                    tot = d + dist[v]
                    if best == -1 or tot < best:
                        best = tot
                v = u + 1
                cv = g[v]
                if cv == 1:
                    g[v] = 3
                    dist[v] = d
                    ap(v)
                elif cv == 2:
                    tot = d + dist[v]
                    if best == -1 or tot < best:
                        best = tot
                v = u - w
                cv = g[v]
                if cv == 1:
                    g[v] = 3
                    dist[v] = d
                    ap(v)
                elif cv == 2:
                    tot = d + dist[v]
                    if best == -1 or tot < best:
                        best = tot
                v = u + w
                cv = g[v]
                if cv == 1:
                    g[v] = 3
                    dist[v] = d
                    ap(v)
                elif cv == 2:
                    tot = d + dist[v]
                    if best == -1 or tot < best:
                        best = tot
                if best == d:
                    break
            if best != -1:
                return best
            fe = nxt
            le += 1
    return -1


def _solve_data(data):
    toks = data.split()
    if not toks:
        return []
    t = int(toks[0])
    idx = 1
    out = []
    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        w = c + 2
        n = (r + 2) * w
        grid = bytearray(n)
        s = -1
        e = -1
        off = w + 1
        for _row in range(r):
            row = toks[idx]
            idx += 1
            p = row.find(b"S")
            if p != -1:
                s = off + p
            p = row.find(b"E")
            if p != -1:
                e = off + p
            grid[off:off + c] = row.translate(_TR)
            off += w
        out.append(str(_solve_one(grid, w, n, s, e)))
    return out


def main(argv):
    if len(argv) >= 3:
        in_path = argv[1]
        out_path = argv[2]
        with open(in_path, "rb") as f:
            data = f.read()
        out = _solve_data(data)
        with open(out_path, "wb") as f:
            f.write(("\n".join(out) + "\n").encode() if out else b"")
        return 0
    # The grader runs the entry in a container with /input and /output
    # mounted; outside a container it hands the same directories over
    # as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR instead. Honour the
    # environment first, fall back to the container paths, so the same
    # program grades identically under both drivers.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = os.listdir(in_dir)
    except OSError:
        data = sys.stdin.buffer.read()
        out = _solve_data(data)
        sys.stdout.write("\n".join(out) + "\n" if out else "")
        return 0
    names.sort()
    in_path = os.path.join(in_dir, names[0])
    stem = names[0][:-3] if names[0].endswith(".in") else names[0]
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, stem + ".out")
    with open(in_path, "rb") as f:
        data = f.read()
    out = _solve_data(data)
    with open(out_path, "wb") as f:
        f.write(("\n".join(out) + "\n").encode() if out else b"")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
