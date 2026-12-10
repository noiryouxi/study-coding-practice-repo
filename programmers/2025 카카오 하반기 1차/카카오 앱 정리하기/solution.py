from collections import deque

# 1: 오른쪽, 2: 아래, 3: 왼쪽, 4: 위
dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def solution(board, commands):
    H, W = len(board), len(board[0])

    # 앱 정보: [x, y, 한 변의 길이 - 1]
    apps = {}

    for y in range(H):
        for x in range(W):
            app = board[y][x]

            if app == 0 or app in apps:
                continue

            size = 1

            while y + size < H and board[y + size][x] == app:
                size += 1

            apps[app] = [x, y, size - 1]

    def overflow(app):
        x, y, s = app

        return (
            x < 0 or x + s >= W or
            y < 0 or y + s >= H
        )

    def overlap(a, b):
        x1, y1, s1 = a
        x2, y2, s2 = b

        return not (
            x1 + s1 < x2 or
            x1 > x2 + s2 or
            y1 + s1 < y2 or
            y1 > y2 + s2
        )

    def move_app(app_id, direction, cnt, to_move):
        dx, dy = dirs[direction - 1]
        app = apps[app_id]

        for _ in range(cnt):
            app[0] += dx
            app[1] += dy

            # 한 칸 이동 중 격자 밖으로 나간 경우
            if cnt == 1 and overflow(app):
                to_move.append(app_id)
                break

            # 다른 앱과 충돌하는지 확인
            for other_id in apps:
                if other_id == app_id or other_id in to_move:
                    continue

                if overlap(app, apps[other_id]):
                    move_app(
                        other_id,
                        direction,
                        1,
                        to_move
                    )

    for app_id, direction in commands:
        to_move = deque()

        # 명령받은 앱 이동
        move_app(app_id, direction, 1, to_move)

        # 격자 밖으로 나간 앱을 반대편에서 다시 진입시킴
        while to_move:
            now = to_move[0]
            app = apps[now]
            s = app[2]

            if direction == 1:
                app[0] = -1 - s
            elif direction == 2:
                app[1] = -1 - s
            elif direction == 3:
                app[0] = W
            else:
                app[1] = H

            # 앱 크기만큼 이동하며 충돌 처리
            move_app(now, direction, s + 1, to_move)

            to_move.popleft()

    # 최종 보드 생성
    answer = [[0] * W for _ in range(H)]

    for app_id, (x, y, s) in apps.items():
        for r in range(y, y + s + 1):
            for c in range(x, x + s + 1):
                answer[r][c] = app_id

    return answer