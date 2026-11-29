import numpy as np

rng = np.random.default_rng(seed=123)

pomiary = rng.normal(100, 25, [20, 6])
pomiary[[2, 7, 14], 3] = np.nan
pomiary[[5, 11], 1] = -999.0

pomiary = np.where(pomiary < 0, np.nan, pomiary)
srednie = np.nanmean(pomiary, axis=0)
pomiary = np.where(np.isnan(pomiary), srednie, pomiary)

etykiety = np.where(pomiary<85, "Niski", np.where(pomiary<=115, "Norma", "Wysoki"))

# etykiety2 = np.select([pomiary<85, (pomiary>=85) & (pomiary<=115), pomiary>115], ["Niski", "Norma", "Wysoki"], default="Nieznany")
# print(etykiety == etykiety2)

print(f"Niskie wyniki pomiarów: {np.sum(etykiety == "Niski")}\nNormalne wyniki pomiarów: {np.sum(etykiety == "Norma")}\nWysokie wyniki pomiarów: {np.sum(etykiety == "Wysoki")}")