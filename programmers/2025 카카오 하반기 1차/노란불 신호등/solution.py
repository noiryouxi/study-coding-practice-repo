from math import gcd

def solution(signals):
    t = 1

    # 모든 신호등의 전체 주기의 최소공배수
    period = 1

    for G, Y, R in signals:
        T = G + Y + R
        period = period * T // gcd(period, T)

    # 한 번의 전체 반복 주기 동안 탐색
    for t in range(1, period + 1):
        for G, Y, R in signals:
            T = G + Y + R

            if not (G <= (t - 1) % T < G + Y):
                break
        else:
            return t

    return -1
