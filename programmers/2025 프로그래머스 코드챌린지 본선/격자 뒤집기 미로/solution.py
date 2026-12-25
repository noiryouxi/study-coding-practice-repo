def solution(visible, hidden, k):
    n = len(visible)
    m = len(visible[0])

    even = n % 2 == 0 and m % 2 == 0
    answer = 0

    # 행 뒤집기 조합 완전탐색
    for mask in range(1 << n):

        # 행을 뒤집는 비용
        total = -mask.bit_count() * k

        # 각 행의 뒤집기 상태 반영
        front = []
        back = []

        for i in range(n):
            if mask & (1 << i):
                front.append(hidden[i])
                back.append(visible[i])
            else:
                front.append(visible[i])
                back.append(hidden[i])

        min_loss = float('inf')

        for j in range(m):
            # a : 열을 뒤집지 않는 경우
            # b : 열을 뒤집는 경우
            a = 0
            b = -k

            min_a = 101
            min_b = 101

            for i in range(n):
                x = front[i][j]
                y = back[i][j]

                a += x
                b += y

                # 제외 가능한 격자의 최솟값
                if even and (i + j) % 2 == 1:
                    if x < min_a:
                        min_a = x

                    if y < min_b:
                        min_b = y

            # 모든 격자를 방문하는 경우
            best = max(a, b)
            total += best

            if even:
                # 현재 열에서 한 칸을 제외하는 경우
                skip = max(a - min_a, b - min_b)

                # 한 칸 제외 시 최소 손실 갱신
                min_loss = min(min_loss, best - skip)

        # 짝수 × 짝수라면 반드시 한 칸 제외
        if even:
            total -= min_loss

        answer = max(answer, total)

    return answer