import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1200
jam = rng.integers(7, 22, n)
jumlah_orang = rng.integers(0, 61, n)
jumlah_ac = rng.integers(0, 5, n)
komputer_aktif = rng.integers(0, 31, n)
suhu_luar = rng.normal(30, 3.5, n).clip(22, 38)

energi_kwh = (
    0.35
    + 0.045 * jumlah_orang
    + 1.15 * jumlah_ac
    + 0.075 * komputer_aktif
    + 0.11 * np.maximum(suhu_luar - 25, 0)
    + 0.35 * np.sin(2 * np.pi * jam / 24)
    + rng.normal(0, 0.65, n)
).clip(0.1)

df = pd.DataFrame({
    "jam":jam,
    "jumlah_orang":jumlah_orang,
    "jumlah_ac":jumlah_ac,
    "komputer_aktif":komputer_aktif,
    "suhu_luar":suhu_luar,
    "energi_kwh":energi_kwh
})

df.head()