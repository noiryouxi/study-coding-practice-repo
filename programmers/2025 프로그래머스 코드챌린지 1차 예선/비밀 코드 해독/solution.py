from itertools import combinations

def solution(n, q, ans):
    result = 0

    # 1부터 n까지의 숫자 중 5개를 선택하는 모든 조합
    for code in combinations(range(1, n + 1), 5):
        # 모든 시도의 응답이 일치하는지 확인
        for query, answer in zip(q, ans):
            # 비밀 코드와 입력한 숫자의 교집합 개수
            if len(set(code) & set(query)) != answer:
                break
        else:
            # 모든 조건을 만족하면 가능한 비밀 코드
            result += 1

    return result