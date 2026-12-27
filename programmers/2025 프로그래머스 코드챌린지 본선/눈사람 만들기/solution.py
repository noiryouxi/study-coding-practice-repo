from collections import deque


def solution(grid):
    n = len(grid)
    m = len(grid[0])

    # 테두리에 벽을 추가하여 범위 검사 생략
    w = m + 2
    board = '#' * w
    board += ''.join('#' + row + '#' for row in grid)
    board += '#' * w

    directions = (-1, 1, -w, w)

    # 눈덩이 위치
    start = board.find('o')
    end = board.find('o', start + 1)

    # BFS
    parent = [-1] * len(board)
    parent[start] = start

    q = deque([start])
    size = 0

    while q:
        cur = q.popleft()
        size += 1

        for d in directions:
            nxt = cur + d

            if board[nxt] == '#' or parent[nxt] != -1:
                continue

            parent[nxt] = cur
            q.append(nxt)

    # 최단 경로 복원
    path = []
    cur = end

    while cur != start:
        path.append(cur)
        cur = parent[cur]

    path.append(start)
    path.reverse()

    dist = len(path) - 1

    # 모든 조합이 가능한 경우
    def all_count():
        return sum(s // 2 for s in range(dist + 1, size + 1))

    # 이동 가능한 인접 칸
    def neighbors(pos):
        return [
            pos + d for d in directions
            if board[pos + d] != '#'
        ]

    # 최단 경로 내부에 분기점이 존재하는 경우
    for pos in path[1:-1]:
        if len(neighbors(pos)) >= 3:
            return all_count()

    # 눈덩이 바깥쪽으로 이동하면서
    # 막다른 길 또는 분기점까지의 거리를 구한다.
    def explore(cur, prev, target):
        distance = 0

        while True:
            adj = neighbors(cur)

            # 분기점
            if len(adj) >= 3:
                return distance, True

            # 막다른 길
            if len(adj) == 1:
                return distance, False

            # 이전 위치가 아닌 방향으로 이동
            nxt = adj[0] if adj[1] == prev else adj[1]

            prev, cur = cur, nxt
            distance += 1

            # 순환 경로
            if cur == target:
                return distance, None

    left, left_branch = explore(start, path[1], end)
    right, right_branch = explore(end, path[-2], start)

    # 순환 경로인 경우
    if left_branch is None or right_branch is None:
        return all_count()

    # 양쪽 모두 분기점이 있는 경우
    if left_branch and right_branch:
        return all_count()

    answer = 0

    # 양쪽 모두 막다른 길인 경우
    if not left_branch and not right_branch:
        small = dist + min(left, right)
        large = dist + max(left, right)

        for s in range(dist + 1, size + 1):
            lo = max(1, s - large)
            hi = min(s // 2, small)

            answer += max(0, hi - lo + 1)

    # 한쪽에만 분기점이 있는 경우
    else:
        # 오른쪽에 분기점이 있도록 통일
        if left_branch:
            left, right = right, left

        for s in range(dist + 1, size + 1):
            max_a = max(dist + left, s - right - 2)

            answer += min(s // 2, max_a)

    return answer