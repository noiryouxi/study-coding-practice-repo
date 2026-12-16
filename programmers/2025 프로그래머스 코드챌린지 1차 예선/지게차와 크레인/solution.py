from collections import deque

def solution(storage, requests):
    n = len(storage)
    m = len(storage[0])

    # 창고 외부를 표현하기 위해 테두리를 한 칸씩 확장
    board = [[''] * (m + 2) for _ in range(n + 2)]

    for i in range(n):
        for j in range(m):
            board[i + 1][j + 1] = storage[i][j]

    # 상하좌우
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    for request in requests:
        target = request[0]

        if len(request) == 2:
            # 크레인: 해당 종류 전부 제거
            for i in range(1, n + 1):
                for j in range(1, m + 1):
                    if board[i][j] == target:
                        board[i][j] = ''

        else:
            # 지게차: 외부와 연결된 빈 공간 탐색
            visited = [[False] * (m + 2) for _ in range(n + 2)]
            queue = deque([(0, 0)])
            visited[0][0] = True

            remove = []

            while queue:
                x, y = queue.popleft()

                for dx, dy in directions:
                    nx, ny = x + dx, y + dy

                    if not (0 <= nx < n + 2 and 0 <= ny < m + 2):
                        continue

                    if visited[nx][ny]:
                        continue

                    visited[nx][ny] = True

                    if board[nx][ny] == '':
                        # 빈 공간이면 계속 탐색
                        queue.append((nx, ny))

                    elif board[nx][ny] == target:
                        # 요청한 종류의 컨테이너면 제거 대상
                        remove.append((nx, ny))

            # 탐색이 끝난 후 한꺼번에 제거
            for x, y in remove:
                board[x][y] = ''

    # 남아 있는 컨테이너 개수
    answer = 0

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if board[i][j] != '':
                answer += 1

    return answer