def gradient_descent(w, alpha, iterations=100):

    for _ in range(iterations):
        gradient = 2 * w - 6
        w = w - alpha * gradient

    cost = w**2 - 6*w + 10

    print(f"Optimal w: {w:.6f}")
    print(f"Minimum cost: {cost:.6f}")


gradient_descent(0, 1.1)