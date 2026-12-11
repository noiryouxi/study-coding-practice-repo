def solution(depth, money, excavate):
    n = len(depth)

    dp = [[0] * n for _ in range(n)]
    choice = [[0] * n for _ in range(n)]

    # 구간 길이가 짧은 것부터 계산
    for length in range(1, n + 1):
        for l in range(n - length + 1):
            r = l + length - 1

            best = float('inf')

            for k in range(l, r + 1):
                left = dp[l][k - 1] if k > l else 0
                right = dp[k + 1][r] if k < r else 0

                cost = depth[k] + max(left, right)

                if cost < best:
                    best = cost
                    choice[l][r] = k

            dp[l][r] = best

    # DP에서 구한 최적 탐색 전략 실행
    l, r = 0, n - 1

    while l <= r:
        k = choice[l][r]

        result = excavate(k + 1)

        if result == 0:
            return k + 1
        elif result == -1:
            r = k - 1
        else:
            l = k + 1