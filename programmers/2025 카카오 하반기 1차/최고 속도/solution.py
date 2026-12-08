import heapq
from collections import defaultdict

def solution(city, road):
    m = len(road)

    # 1. 도로별 분할 지점 생성
    points = [set() for _ in range(m)]
    cameras = defaultdict(list)

    for i, (x1, y1, x2, y2, limit) in enumerate(road):
        mid = ((x1 + x2) // 2, (y1 + y2) // 2)

        points[i].add((x1, y1))
        points[i].add((x2, y2))
        points[i].add(mid)

        cameras[mid].append(limit)

        # 도시 위치 추가
        for x, y in city:
            if x1 == x2:
                if x == x1 and y1 <= y <= y2:
                    points[i].add((x, y))
            else:
                if y == y1 and x1 <= x <= x2:
                    points[i].add((x, y))

    # 2. 도로 교차점 추가
    for i in range(m):
        x1, y1, x2, y2, _ = road[i]

        for j in range(i + 1, m):
            a, b, c, d, _ = road[j]

            # 세로 도로와 가로 도로
            if x1 == x2 and b == d:
                x, y = x1, b

                if min(a, c) <= x <= max(a, c) and \
                   min(y1, y2) <= y <= max(y1, y2):
                    points[i].add((x, y))
                    points[j].add((x, y))

            # 가로 도로와 세로 도로
            elif y1 == y2 and a == c:
                x, y = a, y1

                if min(x1, x2) <= x <= max(x1, x2) and \
                   min(b, d) <= y <= max(b, d):
                    points[i].add((x, y))
                    points[j].add((x, y))

    # 3. 카메라 제한 속도 통합
    camera = {
        p: min(limits)
        for p, limits in cameras.items()
    }

    # 4. 정점 번호 부여
    ids = {}
    coords = []

    def get_id(p):
        if p not in ids:
            ids[p] = len(coords)
            coords.append(p)
        return ids[p]

    # 모든 도로의 정점 등록
    for arr in points:
        for p in arr:
            get_id(p)

    # 그래프 초기화
    graph = [[] for _ in range(len(coords))]

    # 5. 인접 정점 연결
    for i, (x1, y1, x2, y2, limit) in enumerate(road):
        arr = list(points[i])

        if x1 == x2:
            arr.sort(key=lambda p: p[1])
        else:
            arr.sort(key=lambda p: p[0])

        for k in range(len(arr) - 1):
            u = ids[arr[k]]
            v = ids[arr[k + 1]]

            graph[u].append(v)
            graph[v].append(u)

    # 6. 최대 병목 다익스트라
    start = ids[tuple(city[0])]

    dist = [0] * len(coords)
    dist[start] = float('inf')

    pq = [(-float('inf'), start)]

    while pq:
        neg, u = heapq.heappop(pq)
        cur = -neg

        if cur < dist[u]:
            continue

        for v in graph[u]:
            # 다음 정점이 카메라 위치라면 제한 속도 적용
            limit = camera.get(coords[v], float('inf'))
            nd = min(cur, limit)

            if nd > dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (-nd, v))

    # 7. 정답 반환
    answer = []

    for p in city[1:]:
        value = dist[ids[tuple(p)]]

        if value == float('inf'):
            answer.append(0)
        else:
            answer.append(value)

    return answer