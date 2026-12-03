from functools import lru_cache

def solution(cost, hint):
    n = len(cost)

    @lru_cache(None)
    def dp(i, counts):
        if i == n:
            return 0

        # 현재 스테이지의 힌트권 개수
        cnt = counts & 31
        ans = float('inf')

        # 현재 스테이지에서 사용할 힌트권 개수
        for k in range(min(cnt, n - 1) + 1):
            remain = cnt - k

            # 현재 스테이지 클리어 비용
            base = cost[i][k]

            # 현재 스테이지의 힌트권 개수를 제거
            nxt = counts >> 5

            # 다음 스테이지부터의 힌트권 개수
            if i < n - 1:
                # 번들 미구매
                ans = min(ans, base + dp(i + 1, nxt))

                # 번들 구매
                bundle = hint[i]
                temp = nxt

                for card in bundle[1:]:
                    shift = (card - i - 2) * 5
                    value = (temp >> shift) & 31
                    temp += 1 << shift

                ans = min(
                    ans,
                    base + bundle[0] + dp(i + 1, temp)
                )
            else:
                ans = min(ans, base)

        return ans

    return dp(0, 0)