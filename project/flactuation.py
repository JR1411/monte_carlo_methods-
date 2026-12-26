import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


df = pd.read_csv("./phi4_results.csv")

beta = df.beta
chi_m = df.chi_M


def flactuation(chi, L):
    return np.sqrt(chi) / L


plt.scatter(beta[0:30], flactuation(chi_m[0:30], 8), label="L=8")
plt.scatter(beta[31:60], flactuation(chi_m[31:60], 12), label="L=12")
plt.scatter(beta[61:90], flactuation(chi_m[61:90], 16), label="L=16")
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel(r"flactuation $\frac{\sqrt{\chi_M}}{L}$", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.legend(fontsize=15)
plt.show()


plt.scatter(beta[91:105], flactuation(chi_m[91:105], 8), label="L=8")
plt.scatter(beta[106:120], flactuation(chi_m[106:120], 12), label="L=12")
plt.scatter(beta[121:135], flactuation(chi_m[121:135], 16), label="L=16")
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel(r"flactuation $\frac{\sqrt{\chi_M}}{L}$", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.legend(fontsize=15)
plt.show()


plt.scatter(beta[136:150], flactuation(chi_m[136:150], 8), label="L=8")
plt.scatter(beta[151:165], flactuation(chi_m[151:165], 12), label="L=12")
plt.scatter(beta[166:180], flactuation(chi_m[166:180], 16), label="L=16")
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel(r"flactuation $\frac{\sqrt{\chi_M}}{L}$", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.legend(fontsize=15)
plt.show()
