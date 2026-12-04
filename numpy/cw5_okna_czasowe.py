import numpy as np
rng = np.random.default_rng(seed=55)

ruch = rng.normal(500, 40, (1440,))
t = np.arange(0, 1440)
ruch += 150*np.sin(2*np.pi*t/1440)

ruch[[310, 890, 1250]] += 450

dx = np.diff(ruch)
print(np.where(dx > 250)[0])

godziny = ruch.reshape((24, 60))
srednia_h = np.mean(godziny, axis=1)
max_h = np.max(godziny, axis=1)
p95_h = np.percentile(godziny, 95, axis=1)

print(np.argmax(srednia_h))