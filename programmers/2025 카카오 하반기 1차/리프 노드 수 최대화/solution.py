def solution(dist_limit, split_limit):
    answer = 1

    p = 1
    i = 0

    # 2분배층의 개수 탐색
    while p <= split_limit:
        # 남은 분배도로 가능한 최대 3분배층 개수
        q = split_limit // p
        j = 0

        while q >= 3:
            q //= 3
            j += 1

        cur = 1
        remain = dist_limit
        leaf = 0
        prod = 1

        # 2분배층 다음 3분배층
        for k, count in ((2, i), (3, j)):
            for _ in range(count):
                if remain == 0:
                    break

                old = cur
                use = min(old, remain)

                # 분배하지 않은 노드는 리프
                leaf += old - use

                # 분배도 갱신
                prod *= k

                # 다음 깊이의 노드 수
                cur = use * k
                remain -= use

                if use < old:
                    break

            if remain == 0 or use < old if count > 0 else False:
                break

        # 마지막 깊이의 노드는 모두 리프
        answer = max(answer, leaf + cur)

        p *= 2
        i += 1

    return answer