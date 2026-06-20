from core.erlang import erlang_b


def moe_function(A, N):

    if N <= 1:
        return 0

    bn1 = erlang_b(A, N - 1)
    bn = erlang_b(A, N)

    return A * (bn1 - bn)


def hitung_moe(A, cost, revenue):

    ratio = cost / revenue

    optimum = None

    data = []

    for N in range(2, 51):

        fn = moe_function(A, N)
        fn_next = moe_function(A, N + 1)

        data.append({
            "N": N,
            "FN": fn,
            "FN_NEXT": fn_next
        })

        if fn_next < ratio <= fn:
            optimum = N

    return {
        "ratio": ratio,
        "optimum": optimum,
        "tabel": data
    }