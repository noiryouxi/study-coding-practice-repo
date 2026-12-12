from collections import deque

def solution(m, n, h, w, drops):
    INF = len(drops) + 1
    rain = [[INF] * n for _ in range(m)]

    for i, (r, c) in enumerate(drops):
        rain[r][c] = i + 1

    W = n - w + 1

    # 가로 방향 구간 최솟값
    horizontal = [[0] * W for _ in range(m)]

    for r in range(m):
        dq = deque()

        for c in range(n):
            while dq and rain[r][dq[-1]] >= rain[r][c]:
                dq.pop()

            dq.append(c)

            while dq and dq[0] <= c - w:
                dq.popleft()

            if c >= w - 1:
                horizontal[r][c - w + 1] = rain[r][dq[0]]

    best = -1
    answer = [0, 0]

    # 세로 방향 구간 최솟값
    for c in range(W):
        dq = deque()

        for r in range(m):
            while dq and horizontal[dq[-1]][c] >= horizontal[r][c]:
                dq.pop()

            dq.append(r)

            while dq and dq[0] <= r - h:
                dq.popleft()

            if r >= h - 1:
                value = horizontal[dq[0]][c]
                start_r = r - h + 1

                if value > best:
                    best = value
                    answer = [start_r, c]

                elif value == best:
                    if [start_r, c] < answer:
                        answer = [start_r, c]

    return answer