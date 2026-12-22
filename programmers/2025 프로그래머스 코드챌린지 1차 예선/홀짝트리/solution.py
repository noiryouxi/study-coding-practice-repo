def solution(nodes, edges):
    graph = {node: [] for node in nodes}

    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)

    visited = set()
    answer = [0, 0]

    for start in nodes:
        if start in visited:
            continue

        stack = [start]
        visited.add(start)

        same = 0
        different = 0

        while stack:
            node = stack.pop()

            # 노드 번호 홀짝과 차수 홀짝 비교
            p = node % 2
            d = len(graph[node]) % 2

            if p == d:
                same += 1
            else:
                different += 1

            for nxt in graph[node]:
                if nxt not in visited:
                    visited.add(nxt)
                    stack.append(nxt)

        # 홀짝 트리: p == d인 노드가 하나
        if same == 1:
            answer[0] += 1

        # 역홀짝 트리: p != d인 노드가 하나
        if different == 1:
            answer[1] += 1

    return answer