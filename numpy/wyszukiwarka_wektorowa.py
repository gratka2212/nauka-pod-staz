import numpy as np
rng = np.random.default_rng(seed=7)

baza_produktow = rng.normal(size=[500, 16])
zapytania = rng.normal(size=[3, 16])

baza_norm = baza_produktow/(np.sqrt(np.sum(baza_produktow**2, axis=1, keepdims=True)))

normy_baza = np.linalg.norm(baza_norm, axis=1)
assert np.allclose(normy_baza, 1), "Nie są równe 1"

podobienstwa = zapytania @ baza_norm.T
top3_z1 = np.partition(podobienstwa[0], 3)[-3:]
top3_z2 = np.partition(podobienstwa[1], 3)[-3:]
top3_z3 = np.partition(podobienstwa[2], 3)[-3:]

print([top3_z1, top3_z2, top3_z3])