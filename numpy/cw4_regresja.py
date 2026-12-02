import numpy as np
rng = np.random.default_rng(seed=2026)

x = rng.normal(size=(300, 3))
w_true = np.array([4.5, -2.0, 1.2])
b_true = 3.0
epsilon = rng.normal(loc=0, scale=0.5, size=(300,))

y = x@w_true + b_true + epsilon

w = np.zeros(3)
b = 0.0
lr = 0.05
epoki = 200
n = x.shape[0]
for i in range(epoki):
    y_hat = x@w+b
    e = y_hat-y
    gw = (2/n) * x.T @ e
    gb = (2/n) * np.sum(e)
    w = w - lr*gw
    b = b - lr*gb

print(w, w_true)
print(b, b_true)
assert np.allclose(w, w_true, atol=0.15), "wagi nie zbiegły do oczekiwanych wartości"