class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        dirs = ((1, 0), (0, 1), (-1, 0), (0, -1))
        ROW, COL = len(heights), len(heights[0])
        visited_pacific, visited_atlantic = set(), set()

        def dfs(i, j, visited):
            for nr, nc in dirs:
                new_i, new_j = i + nr, j + nc
                if (
                    0 <= new_i <= ROW - 1 and
                    0 <= new_j <= COL - 1 and
                    (new_i, new_j) not in visited and
                    heights[new_i][new_j] >= heights[i][j]
                ):
                    visited.add((new_i, new_j))
                    dfs(new_i, new_j, visited)

        for r in range(ROW):
            for c in range(COL):
                if r > 0 and c > 0:
                    continue
                visited_pacific.add((r, c))
                dfs(r, c, visited_pacific)

        for r in range(ROW):
            for c in range(COL):
                if r < ROW - 1 and c < COL - 1:
                    continue
                visited_atlantic.add((r, c))
                dfs(r, c, visited_atlantic)

        result = visited_pacific & visited_atlantic
        return [list(t) for t in result]