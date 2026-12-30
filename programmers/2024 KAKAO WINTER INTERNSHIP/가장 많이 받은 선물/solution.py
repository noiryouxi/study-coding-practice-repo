def solution(friends, gifts):
    n = len(friends)

    # 친구 이름을 인덱스로 변환
    idx = {name: i for i, name in enumerate(friends)}

    # 선물을 주고받은 기록
    graph = [[0] * n for _ in range(n)]

    # 선물 지수
    score = [0] * n

    # 다음 달에 받을 선물 개수
    receive = [0] * n

    # 선물 기록 저장
    for gift in gifts:
        a, b = gift.split()

        x = idx[a]
        y = idx[b]

        graph[x][y] += 1

        score[x] += 1
        score[y] -= 1

    # 모든 친구 쌍 비교
    for i in range(n):
        for j in range(i + 1, n):

            # i가 더 많이 준 경우
            if graph[i][j] > graph[j][i]:
                receive[i] += 1

            # j가 더 많이 준 경우
            elif graph[i][j] < graph[j][i]:
                receive[j] += 1

            # 주고받은 개수가 같은 경우
            else:
                if score[i] > score[j]:
                    receive[i] += 1

                elif score[i] < score[j]:
                    receive[j] += 1

    return max(receive)