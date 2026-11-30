import numpy as np
rng = np.random.default_rng(seed=42)

obrazy = rng.integers(0, 256, size=[32, 64, 64, 3])

obrazy_float = np.float32(obrazy) / 255

mean_rgb = np.array([0.485, 0.456, 0.406], dtype=np.float32)
std_rgb = np.array([0.229, 0.224, 0.225], dtype=np.float32)

obrazy_norm = (obrazy_float - mean_rgb) / std_rgb

obrazy_final = np.transpose(obrazy_norm, [0, 3, 1, 2])

assert np.shape(obrazy_final) == (32, 3, 64, 64), "Zły wymiar"