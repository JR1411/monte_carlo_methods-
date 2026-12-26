import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("./phi4_results.csv")

beta = df["beta"]
magnetization = df["M"]
M_err = df["M_err"]

plt.errorbar(beta[0:30], magnetization[0:30],
             yerr=M_err[0:30], fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[31:60], magnetization[31:60],
             yerr=M_err[31:60], fmt="^", label="L=12", capsize=2)
plt.errorbar(beta[61:90], magnetization[61:90],
             yerr=M_err[61:90], fmt="s", label="L=16", capsize=2)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel("M", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.legend(fontsize=15)
plt.show()


plt.errorbar(beta[91:105], magnetization[91:105],
             yerr=M_err[91:105], fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[106:120], magnetization[106:120],
             yerr=M_err[106:120], fmt="^", label="L=12", capsize=2)
plt.errorbar(beta[121:135], magnetization[121:135],
             yerr=M_err[121:135], fmt="s", label="L=16", capsize=2)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel("M", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.legend(fontsize=15)
plt.show()


plt.errorbar(beta[136:150], magnetization[136:150],
             yerr=M_err[136:150], fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[151:165], magnetization[161:175],
             yerr=M_err[151:165], fmt="^", label="L=12", capsize=2)
plt.errorbar(beta[166:180], magnetization[166:180],
             yerr=M_err[166:180], fmt="s", label="L=16", capsize=2)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel("M", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.legend(fontsize=15)
plt.show()
