from collections import deque

def solution(h, grid, panels, seqs):
    n, m = len(grid), len(grid[0])
    k = len(panels)

    # 엘리베이터 위치
    for r in range(n):
        for c in range(m):
            if grid[r][c] == '@':
                er, ec = r, c

    pos = [(f - 1, r - 1, c - 1) for f, r, c in panels]

    def bfs(sr, sc):
        dist = [[-1] * m for _ in range(n)]
        dist[sr][sc] = 0
        q = deque([(sr, sc)])

        while q:
            r, c = q.popleft()

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc

                if 0 <= nr < n and 0 <= nc < m:
                    if grid[nr][nc] != '#' and dist[nr][nc] == -1:
                        dist[nr][nc] = dist[r][c] + 1
                        q.append((nr, nc))

        return dist

    # 패널 및 엘리베이터 거리
    pd = [bfs(r, c) for f, r, c in pos]
    ed = bfs(er, ec)

    INF = float('inf')
    D = [[INF] * k for _ in range(k)]

    for i in range(k):
        fi, ri, ci = pos[i]

        for j in range(k):
            fj, rj, cj = pos[j]

            if fi == fj:
                d = pd[i][rj][cj]
                if d >= 0:
                    D[i][j] = d
            else:
                a = pd[i][er][ec]
                b = ed[rj][cj]

                if a >= 0 and b >= 0:
                    D[i][j] = a + abs(fi - fj) + b

    # 선행 조건
    pre = [0] * k
    for a, b in seqs:
        pre[b - 1] |= 1 << (a - 1)

    FULL = (1 << k) - 1

    # DP
    dp = [[INF] * k for _ in range(1 << k)]

    # 1번 패널 위치에서 출발하지만 아직 활성화하지 않음
    start_mask = 0
    start_pos = 0

    # 별도의 시작 상태를 추가하기 위해 dp의 마지막 인덱스를 k로 사용
    dp = [[INF] * (k + 1) for _ in range(1 << k)]
    dp[0][k] = 0

    for mask in range(1 << k):
        for last in range(k + 1):
            cur = dp[mask][last]

            if cur == INF:
                continue

            for nxt in range(k):
                bit = 1 << nxt

                if mask & bit:
                    continue

                if (pre[nxt] & mask) != pre[nxt]:
                    continue

                if last == k:
                    # 최초 위치는 1번 패널의 위치
                    cost = 0 if nxt == 0 else D[0][nxt]
                else:
                    cost = D[last][nxt]

                if cost == INF:
                    continue

                nm = mask | bit
                dp[nm][nxt] = min(
                    dp[nm][nxt],
                    cur + cost
                )

    return min(dp[FULL][:k])