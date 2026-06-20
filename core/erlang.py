from math import factorial


def erlang_b(A, N):

    numerator = (A ** N) / factorial(N)

    denominator = 0

    for i in range(N + 1):
        denominator += (A ** i) / factorial(i)

    return numerator / denominator