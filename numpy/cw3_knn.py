import numpy as np
rng = np.random.default_rng(seed=99)

x_train = rng.normal(size=[200,5])
x_test = rng.normal(size=[15,5])

y_train = rng.integers(3, size=200)

d = np.sqrt(np.sum((x_test[:, np.newaxis, :] - x_train[np.newaxis, :, :])**2, axis=2))

indeksy_sasiadow = np.argsort(d, axis=1)[:,:5]
etykiety_sasiadow = y_train[indeksy_sasiadow]

y_pred = np.apply_along_axis(lambda w: np.argmax(np.bincount(w)), axis=1, arr=etykiety_sasiadow)

print(x_test, y_pred)