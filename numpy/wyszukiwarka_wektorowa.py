import numpy as np
rng = np.random.default_rng(seed=7)

baza_produktow = rng.normal(size=[500, 16])
zapytania = rng.normal(size=[3, 16])

baza_norm = baza_produktow/(np.sqrt(np.sum(baza_produktow**2, axis=1, keepdims=True)))
zapytania_norm = zapytania/(np.sqrt(np.sum(zapytania**2, axis=1, keepdims=True)))

normy_baza = np.linalg.norm(baza_norm, axis=1)
normy_zapytania = np.linalg.norm(zapytania_norm, axis=1)

assert np.allclose(normy_baza, 1), "elementy bazy nie są równe 1"
assert np.allclose(normy_zapytania, 1), "Zapytania nie są równe 1"

podobienstwa = zapytania_norm @ baza_norm.T
top3_idx = np.argsort(-podobienstwa, axis=1)[:, :3]
top3_wartosci = np.take_along_axis(podobienstwa, top3_idx, axis=1   )

print(top3_idx)
print(top3_wartosci)