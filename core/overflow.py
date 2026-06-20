from core.erlang import erlang_b


def hitung_overflow(A, N):

    # Blocking Erlang B
    blocking = erlang_b(A, N)

    # Mean Overflow
    M = A * blocking

    # Variance Overflow
    V = M * (
        1 - M +
        (A / (N + 1 + M - A))
    )

    # Peakedness Factor
    Z = V / M if M != 0 else 0

    return {
        "blocking": blocking,
        "mean_overflow": M,
        "variance": V,
        "peakedness": Z
    }