from functools import lru_cache

def solution(n, infection, edges, k):
    graph = [[[] for _ in range(n)] for _ in range(3)]

    # 종류별 그래프 생성
    for x, y, t in edges:
        x -= 1
        y -= 1
        t -= 1

        graph[t][x].append(y)
        graph[t][y].append(x)

    # 각 종류별 연결 요소를 비트마스크로 저장
    component = [[0] * n for _ in range(3)]

    for t in range(3):
        visited = [False] * n

        for start in range(n):
            if visited[start]:
                continue

            stack = [start]
            visited[start] = True
            mask = 0

            while stack:
                cur = stack.pop()
                mask |= (1 << cur)

                for nxt in graph[t][cur]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append(nxt)

            # 같은 연결 요소에 속한 모든 노드에 동일한 마스크 저장
            for i in range(n):
                if mask & (1 << i):
                    component[t][i] = mask

    # 현재 감염 상태에서 특정 종류의 파이프를 열었을 때
    # 새롭게 감염되는 노드까지 모두 계산
    def spread(mask, t):
        result = mask

        for i in range(n):
            if mask & (1 << i):
                result |= component[t][i]

        return result

    @lru_cache(None)
    def dfs(mask, remain):
        # 현재 감염된 노드 수
        answer = mask.bit_count()

        if remain == 0 or answer == n:
            return answer

        # A, B, C 중 하나를 선택
        for t in range(3):
            nxt = spread(mask, t)
            answer = max(answer, dfs(nxt, remain - 1))

        return answer

    initial = 1 << (infection - 1)

    return dfs(initial, k)