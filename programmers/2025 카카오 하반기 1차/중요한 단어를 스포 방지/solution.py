def solution(message, spoiler_ranges):
    n = len(message)

    # 각 문자가 스포일러 영역인지 표시
    spoiler = [False] * n

    for start, end in spoiler_ranges:
        for i in range(start, end + 1):
            spoiler[i] = True

    # 단어별 스포일러 여부 확인
    normal_words = set()
    spoiler_words = []

    i = 0
    while i < n:
        if message[i] == ' ':
            i += 1
            continue

        start = i

        while i < n and message[i] != ' ':
            i += 1

        word = message[start:i]

        if any(spoiler[j] for j in range(start, i)):
            spoiler_words.append(word)
        else:
            normal_words.add(word)

    # 중요한 단어 개수 계산
    revealed = set()
    answer = 0

    for word in spoiler_words:
        if word not in normal_words and word not in revealed:
            answer += 1
            revealed.add(word)

    return answer