from os import error
import numpy as np
import matplotlib.pyplot as plt


df = np.loadtxt("./datafile.txt")


data = np.asarray(df)


def blocking(data, nb):
    N = len(data)
    M = N // nb

    blockeddata = data[:M*nb].reshape(M, nb).mean(axis=1)
    mean = np.mean(blockeddata)

    error = np.std(blockeddata) / np.sqrt(M)

    return mean, error


block_sizes = np.unique(np.logspace(0, 4.2, 100).astype(int))

errors = []

for i in block_sizes:
    mean, error = blocking(data, i)
    errors.append(error)


plt.semilogx(block_sizes, errors)
plt.xlabel(r"block sizes $N_b$(log scale)", fontsize=15)
plt.ylabel("statistical error", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.grid()
plt.show()
