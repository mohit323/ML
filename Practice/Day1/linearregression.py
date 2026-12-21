x = [1, 2, 3, 4, 5]
y = [3, 5, 7, 9, 11]

w = 0
b = 0
alpha = 0.01
n = len(x)

for _ in range(2000):

    dw = 0
    db = 0

    for i in range(n):
        prediction = w * x[i] + b
        error = prediction - y[i]

        dw += error * x[i]
        db += error

    dw = (2 / n) * dw
    db = (2 / n) * db

    w = w - alpha * dw
    b = b - alpha * db

print("Slope:", w)
print("Intercept:", b)
print("Prediction for 8 hours:", w * 8 + b)