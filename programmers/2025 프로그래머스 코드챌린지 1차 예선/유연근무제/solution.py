def solution(schedules, timelogs, startday):
    answer = 0

    for i in range(len(schedules)):
        # 출근 인정 시각 계산
        limit = schedules[i] + 10

        # 분이 60 이상이면 시(hour)를 올바르게 보정
        if limit % 100 >= 60:
            limit += 40

        valid = True

        for j in range(7):
            # 현재 요일 계산 (1: 월요일 ~ 7: 일요일)
            day = (startday + j - 1) % 7 + 1

            # 토요일(6), 일요일(7)은 제외
            if day == 6 or day == 7:
                continue

            # 출근 인정 시각보다 늦으면 탈락
            if timelogs[i][j] > limit:
                valid = False
                break

        if valid:
            answer += 1

    return answer