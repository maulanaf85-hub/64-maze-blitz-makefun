"""64-Maze Blitz solver for the make.fun bounty of the same name.

Reads the single case file in /input and writes the answers to
/output/<id>.out (standard input/output are not used).

For every maze in the batch, the fewest steps from 'S' to 'E' (or -1 when
'E' cannot be reached), found with a bidirectional breadth-first search:

- the grid is one flat bytearray padded with a wall border, so neighbour
  lookups never need a bounds check;
- cells are marked 1 = open, 2 = reached from 'S', 3 = reached from 'E';
- the two frontiers expand level by level, always expanding the side whose
  current depth is smaller (ties: the smaller frontier), which keeps the
  two depths within one of each other, so the first meeting of the two
  searches is a shortest path;
- the search stops as soon as one side runs out of frontier, which makes
  unreachable mazes (one side shut in a small pocket) cheap.

Python 3.13, standard library only, deterministic: two runs write
identical bytes.
"""

import os

_TAB = bytes.maketrans(b"#SE.", b"\x00\x01\x01\x01")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    stem = names[0].rsplit(".", 1)[0]
    out_path = os.path.join(out_dir, stem + ".out")

    with open(in_path, "rb") as f:
        toks = f.read().split()

    t = int(toks[0])
    idx = 1
    ans = []
    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        w = c + 2
        g = bytearray(w)
        s = e = -1
        ext = g.extend
        for row_i in range(r):
            row = toks[idx]
            idx += 1
            ext(b"\x00")
            ext(row.translate(_TAB))
            ext(b"\x00")
            j = row.find(b"S")
            if j >= 0:
                s = (row_i + 1) * w + j + 1
            j = row.find(b"E")
            if j >= 0:
                e = (row_i + 1) * w + j + 1
        g += bytearray(w)
        g[s] = 2
        g[e] = 3
        qa = [s]
        qb = [e]
        ha = hb = 0
        da = db = 0
        d = -1
        qaa = qa.append
        qba = qb.append
        while ha < len(qa) and hb < len(qb):
            if da < db or (da == db and len(qa) - ha <= len(qb) - hb):
                end = len(qa)
                da += 1
                while ha < end:
                    p = qa[ha]
                    ha += 1
                    nb = p - 1
                    v = g[nb]
                    if v == 1:
                        g[nb] = 2
                        qaa(nb)
                    elif v == 3:
                        d = da + db
                        break
                    nb = p + 1
                    v = g[nb]
                    if v == 1:
                        g[nb] = 2
                        qaa(nb)
                    elif v == 3:
                        d = da + db
                        break
                    nb = p - w
                    v = g[nb]
                    if v == 1:
                        g[nb] = 2
                        qaa(nb)
                    elif v == 3:
                        d = da + db
                        break
                    nb = p + w
                    v = g[nb]
                    if v == 1:
                        g[nb] = 2
                        qaa(nb)
                    elif v == 3:
                        d = da + db
                        break
                if d >= 0:
                    break
            else:
                end = len(qb)
                db += 1
                while hb < end:
                    p = qb[hb]
                    hb += 1
                    nb = p - 1
                    v = g[nb]
                    if v == 1:
                        g[nb] = 3
                        qba(nb)
                    elif v == 2:
                        d = da + db
                        break
                    nb = p + 1
                    v = g[nb]
                    if v == 1:
                        g[nb] = 3
                        qba(nb)
                    elif v == 2:
                        d = da + db
                        break
                    nb = p - w
                    v = g[nb]
                    if v == 1:
                        g[nb] = 3
                        qba(nb)
                    elif v == 2:
                        d = da + db
                        break
                    nb = p + w
                    v = g[nb]
                    if v == 1:
                        g[nb] = 3
                        qba(nb)
                    elif v == 2:
                        d = da + db
                        break
                if d >= 0:
                    break
        ans.append(str(d))
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write("\n".join(ans).encode())
        f.write(b"\n")


if __name__ == "__main__":
    main()
