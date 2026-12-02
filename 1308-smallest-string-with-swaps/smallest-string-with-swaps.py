class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        dsu = DSU(n)

        for a, b in pairs:
            dsu.union(a, b)

        groups: dict[int, list[str]] = {}
        for i, ch in enumerate(s):
            root = dsu.find(i)
            groups.setdefault(root, []).append(ch)

        for chars in groups.values():
            chars.sort(reverse=True)

        result = [groups[dsu.find(i)].pop() for i in range(n)]
        return "".join(result)