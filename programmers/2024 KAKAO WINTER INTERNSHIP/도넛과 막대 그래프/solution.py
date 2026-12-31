def solution(edges):
    in_degree = [0] * 1000001
    out_degree = [0] * 1000001

    # 진입 차수, 진출 차수 계산
    for a, b in edges:
        out_degree[a] += 1
        in_degree[b] += 1

    start = 0
    donut = 0
    stick = 0
    eight = 0

    for i in range(1, 1000001):

        # 생성된 정점
        if in_degree[i] == 0 and out_degree[i] >= 2:
            start = i

        # 막대 모양 그래프
        elif in_degree[i] >= 1 and out_degree[i] == 0:
            stick += 1

        # 8자 모양 그래프
        elif in_degree[i] >= 2 and out_degree[i] == 2:
            eight += 1

    # 도넛 모양 그래프
    donut = out_degree[start] - stick - eight

    return [start, donut, stick, eight]