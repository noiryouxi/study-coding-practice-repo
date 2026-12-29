from bisect import bisect_left


def solution(s, query):
    pos = {}
    idx = []

    # 알파벳별 등장 위치 및 압축 인덱스
    for i, c in enumerate(s):
        p = pos.setdefault(c, [])
        idx.append(len(p))
        p.append(i)

    # 노드 = [부모, 문자열 번호, 문자 개수, 랭크]
    groups = [
        {c: [None, 0, len(p), 0] for c, p in pos.items()}
    ]

    # 각 알파벳의 구간 시작점 비트셋
    bits = {c: 1 for c in pos}

    # 구간 시작점에 해당하는 Union-Find 노드
    labels = {
        c: [groups[0][c]] + [None] * (len(p) - 1)
        for c, p in pos.items()
    }

    # 각 구간의 끝점 (미포함)
    ends = {
        c: [len(p)] * len(p)
        for c, p in pos.items()
    }

    result = []

    # Union-Find 루트 탐색 + 경로 압축
    def root(a):
        while a[0] is not None:
            if a[0][0] is not None:
                a[0] = a[0][0]
            a = a[0]
        return a

    # i번 문자가 속한 문자열 번호
    def owner(i):
        c = s[i]

        j = (
            bits[c] & ((2 << idx[i]) - 1)
        ).bit_length() - 1

        return root(labels[c][j])[1]

    for q in query:
        t, *args = q.split()

        if t == '5':
            break

        x = int(args[0]) - 1

        # 1번 쿼리
        if t == '1':
            y = int(args[1]) - 1

            if owner(x) == owner(y):
                result.append('YES')
            else:
                result.append('NO')

        # 2번 쿼리
        elif t == '2':
            old = groups[owner(x)]
            gid = len(groups)
            new = {}

            for c in args[1]:
                if c in old:
                    a = old.pop(c)
                    a[1] = gid
                    new[c] = a

            groups.append(new)

        # 3번 쿼리
        elif t == '3':
            y = int(args[1])
            gid = len(groups)
            new = {}

            for c in set(args[2]):
                if c not in pos:
                    continue

                p = pos[c]

                # 해당 알파벳의 압축 인덱스 범위
                l = bisect_left(p, x)
                r = bisect_left(p, y, l)

                if l == r:
                    continue

                b = bits[c]
                lab = labels[c]
                end = ends[c]

                left = (1 << l) - 1

                # l이 속한 구간의 시작점
                j = (b & ((2 << l) - 1)).bit_length() - 1

                # 기존 구간에서 이동하는 문자 개수 차감
                while j < r:
                    k = end[j]
                    a = root(lab[j])

                    a[2] -= min(k, r) - max(j, l)

                    # 해당 문자열에서 알파벳이 사라진 경우
                    if not a[2]:
                        del groups[a[1]][c]

                    # 왼쪽에 남는 구간
                    if j < l:
                        end[j] = l
                    else:
                        lab[j] = None

                    # 오른쪽에 남는 구간
                    if k > r:
                        lab[r] = a
                        end[r] = k

                    j = k

                # 기존 범위의 시작점 제거
                # 새로운 구간 시작점 추가
                bits[c] = (
                    (b & left)
                    | (1 << l)
                    | ((b >> r) << r)
                )

                if k > r:
                    bits[c] |= 1 << r

                # 새로운 문자열에 구간 추가
                new[c] = lab[l] = [None, gid, r - l, 0]
                end[l] = r

            groups.append(new)

        # 4번 쿼리
        elif t == '4':
            y = int(args[1]) - 1

            u, v = sorted((owner(x), owner(y)))

            if u == v:
                continue

            old = groups[u]
            late = groups[v]

            for c, a in late.items():
                if c in old:
                    b = old[c]

                    # Union by Rank
                    if a[3] < b[3]:
                        a, b = b, a

                    if a[3] == b[3]:
                        a[3] += 1

                    b[0] = a
                    a[2] += b[2]

                # 먼저 생성된 문자열 번호 유지
                a[1] = u
                old[c] = a

            late.clear()

    # 5번 쿼리
    for g in groups:
        if g:
            result.append(
                ' '.join(
                    f'{c} {g[c][2]}'
                    for c in sorted(g)
                )
            )

    return result