import matplotlib.pyplot as plt
from core.erlang import erlang_b


def generate_erlang_chart(A):

    channels = []
    blocking = []

    for N in range(1, 31):

        channels.append(N)
        blocking.append(erlang_b(A, N))

    plt.figure(figsize=(8, 5))

    plt.plot(
        channels,
        blocking,
        marker='o'
    )

    plt.title(f'Grafik Erlang B (A = {A})')
    plt.xlabel('Jumlah Kanal')
    plt.ylabel('Blocking Probability')
    plt.grid(True)

    plt.savefig('static/erlang_chart.png')
    plt.close()