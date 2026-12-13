from bisect import bisect_left

def solution(arr, l, r):
    n = len(arr)

    # 누적 길이와 누적합
    ends = []
    sums = []
    total = 0
    total_sum = 0

    for x in arr:
        total += x
        total_sum += x * x
        ends.append(total)
        sums.append(total_sum)

    # 처음부터 pos번째까지의 합
    def prefix(pos):
        if pos <= 0:
            return 0

        i = bisect_left(ends, pos)
        prev_end = ends[i - 1] if i > 0 else 0
        prev_sum = sums[i - 1] if i > 0 else 0

        return prev_sum + (pos - prev_end) * arr[i]

    # pos번째 원소의 값
    def value(pos):
        return arr[bisect_left(ends, pos)]

    # K 계산
    K = prefix(r) - prefix(l - 1)

    # 윈도우 길이
    m = r - l + 1

    # 가능한 시작 위치 개수
    M = total - m + 1

    if M == 1:
        return [K, 1]

    # 윈도우 합의 변화량이 바뀌는 지점
    cuts = {1, M}

    prev = 0

    for e in ends:
        q = prev + 1

        if 1 <= q < M:
            cuts.add(q)

        if 1 <= q - m < M:
            cuts.add(q - m)

        prev = e

    cuts = sorted(cuts)

    C = 0

    # 구간별로 윈도우 합을 등차수열로 계산
    for i in range(len(cuts) - 1):
        a = cuts[i]
        b = cuts[i + 1] - 1

        if a > b:
            continue

        # 시작 위치 a에서의 윈도우 합
        s = prefix(a + m - 1) - prefix(a - 1)

        # 윈도우를 한 칸 이동할 때의 합 변화량
        d = value(a + m) - value(a)

        if d == 0:
            if s == K:
                C += b - a + 1
        else:
            diff = K - s

            if diff % d == 0:
                t = diff // d

                if 0 <= t <= b - a:
                    C += 1

    # 마지막 시작 위치 M 확인
    last_sum = prefix(M + m - 1) - prefix(M - 1)

    if last_sum == K:
        C += 1

    return [K, C]