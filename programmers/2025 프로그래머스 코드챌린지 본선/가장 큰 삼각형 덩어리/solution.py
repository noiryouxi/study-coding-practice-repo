def solution(grid):
    n = len(grid)
    m = len(grid[0])
    size = n * m * 2

    adj = [[] for _ in range(size)]

    # 삼각형 정점 번호
    # (i, j)의 위쪽: 2 * (i*m+j)
    # (i, j)의 아래쪽: 2 * (i*m+j) + 1

    def connect(a, b):
        adj[a].append(b)
        adj[b].append(a)

    # 오른쪽, 아래쪽 칸과 연결 관계 생성
    for i in range(n):
        for j in range(m):
            x = 2 * (i * m + j)
            v = grid[i][j]

            # 오른쪽 칸과 연결
            if j + 1 < m:
                y = x + 2

                if v == 1:
                    right = x + 1
                else:
                    right = x

                if grid[i][j + 1] == 1:
                    left = y
                else:
                    left = y + 1

                connect(right, left)

            # 아래쪽 칸과 연결
            if i + 1 < n:
                y = x + 2 * m

                bottom = x + 1
                top = y

                connect(bottom, top)

    answer = 0
    visited = [False] * size

    def get_max(arr, cycle):
        length = len(arr)
        count = {}
        left = 0
        best = 0

        limit = length if cycle else length

        seq = arr + arr if cycle else arr

        for right, node in enumerate(seq):
            cell = node // 2

            count[cell] = count.get(cell, 0) + 1

            while (count[cell] > 1 or
                   right - left + 1 > limit):

                old = seq[left] // 2
                count[old] -= 1

                if count[old] == 0:
                    del count[old]

                left += 1

            best = max(best, right - left + 1)

        return best

    # 경로 탐색
    def traverse(start):
        arr = []
        prev = -1
        cur = start

        while cur != -1 and not visited[cur]:
            visited[cur] = True
            arr.append(cur)

            nxt = -1

            for v in adj[cur]:
                if v != prev:
                    nxt = v
                    break

            prev, cur = cur, nxt

        return arr

    # 차수가 0 또는 1인 정점부터 경로 탐색
    for s in range(size):
        if not visited[s] and len(adj[s]) < 2:
            arr = traverse(s)
            answer = max(answer, get_max(arr, False))

    # 남은 정점은 사이클
    for s in range(size):
        if visited[s]:
            continue

        arr = traverse(s)
        answer = max(answer, get_max(arr, True))

    return answer