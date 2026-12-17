"""15-puzzle speed sprint: canonical shortest solutions (first in D, L, R, U
order), or the word unsolvable.

Reads the one test file in MAKEFUN_INPUT_DIR (else /input): the count T, then
each board as four lines of four numbers. Writes <id>.out in
MAKEFUN_OUTPUT_DIR (else /output): one line per board, in input order.
"""
import os


def solvable(board):
    # parity of the permutation (blank as tile 16, goal at cell 15) must match
    # the parity of the blank's taxicab distance from its goal cell
    perm = [(t - 1) if t else 15 for t in board]  # cell -> goal cell of its tile
    seen = [False] * 16
    swaps = 0
    for i in range(16):
        if not seen[i]:
            j = i
            n = 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                n += 1
            swaps += n - 1
    b = board.index(0)
    dist = (3 - b // 4) + (3 - b % 4)
    return swaps % 2 == dist % 2


def tables():
    # N[b][p]: the blank's moves from cell b in D, L, R, U order, without the
    # move back to cell p (16: none), each as (new blank cell, delta, N[new][b]).
    # delta[tile] is the change of the Manhattan sum when that tile slides into
    # b; it depends only on the line crossed and the tile's goal row or column.
    T = range(16)
    up = [[1 if (t - 1) >> 2 > k else -1 for t in T] for k in (0, 1, 2)]
    left = [[1 if (t - 1) & 3 > k else -1 for t in T] for k in (0, 1, 2)]
    N = [[[] for p in range(17)] for b in T]
    for b in T:
        r = b >> 2
        c = b & 3
        m = []
        if r < 3:
            m.append((b + 4, up[r]))
        if c:
            m.append((b - 1, [-x for x in left[c - 1]]))
        if c < 3:
            m.append((b + 1, left[c]))
        if r:
            m.append((b - 4, [-x for x in up[r - 1]]))
        for p in [x[0] for x in m] + [16]:
            N[b][p] += [(nb, d, N[nb][b]) for nb, d in m if nb != p]
    return N


def solve(s, h, N):
    # IDA* on the Manhattan sum h of board s (a list, changed in place),
    # children in D, L, R, U order: the first solution at the shortest bound
    # is the canonical answer. f keeps h's parity, so the bound steps by 2.
    # The blank's own cell is never read, so it is left stale: a move costs
    # one store, and one more to put the tile back.
    path = []

    def dfs(b, kids, r, h):
        # r: moves left within the bound; a child is kept when its estimate < r
        for nb, d, nk in kids:
            t = s[nb]
            nh = h + d[t]
            if nh < r:
                if nh == 0:
                    path.append(nb - b)
                    return True
                s[b] = t
                if dfs(nb, nk, r - 1, nh):
                    path.append(nb - b)
                    return True
                s[nb] = t
        return False

    b = s.index(0)
    bound = h
    while not dfs(b, N[b][16], bound, h):
        bound += 2
    return "".join([" RU DL"[x] for x in reversed(path)])


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = [f for f in os.listdir(in_dir) if f[0] != "."][0]
    with open(os.path.join(in_dir, name)) as fh:
        nums = list(map(int, fh.read().split()))
    count = nums[0]
    N = None
    answers = []
    memo = {}
    for i in range(1, 16 * count, 16):
        key = tuple(nums[i:i + 16])
        a = memo.get(key)
        if a is None:
            s = list(key)
            if solvable(s):
                h = 0
                for c in range(16):
                    t = s[c] - 1
                    if t >= 0:
                        h += abs((t >> 2) - (c >> 2)) + abs((t & 3) - (c & 3))
                if h:
                    if N is None:
                        N = tables()
                    a = solve(s, h, N)
                else:
                    a = ""
            else:
                a = "unsolvable"
            memo[key] = a
        answers.append(a)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
