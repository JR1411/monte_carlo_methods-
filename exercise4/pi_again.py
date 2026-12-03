import numpy as np
from jackknife import jackknife_estimation
import random

N_sample = 100000

x = []

for _ in range(10):
    x.append(random.uniform(-1, 1))
