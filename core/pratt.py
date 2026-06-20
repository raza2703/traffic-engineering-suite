from core.erlang import erlang_b


def hitung_pratt(A, C1, C2, C3, Halt):

    # Target ekonomi
    H1 = (C1 / (C2 + C3)) * Halt

    data = []

    kanal_optimum = None

    for N in range(1, 51):

        BN = erlang_b(A, N)
        BN1 = erlang_b(A, N + 1)

        HN = A * (BN - BN1)

        data.append({
            "N": N,
            "BN": BN,
            "HN": HN
        })

        if kanal_optimum is None and HN < H1:
            kanal_optimum = N - 1

    if kanal_optimum is None:
        kanal_optimum = 50

    return {
        "H1": H1,
        "kanal_optimum": kanal_optimum,
        "tabel": data
    }