import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("./phi4_results.csv")

beta = df.beta
binder = df.binder
err_b = df.binder_err


plt.errorbar(beta[0:30], binder[0:30], yerr=err_b[0:30],
             fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[31:60], binder[31:60], yerr=err_b[31:60],
             fmt="^", label="L=12", capsize=2)
plt.errorbar(beta[61:90], binder[61:90], yerr=err_b[61:90],
             fmt="s", label="L=16", capsize=2)
plt.legend(fontsize=15)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel("binder", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.show()


plt.errorbar(beta[91:105], binder[91:105], yerr=err_b[91:105],
             fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[106:120], binder[106:120], yerr=err_b[106:120],
             fmt="^", label="L=12", capsize=2)
plt.errorbar(beta[121:135], binder[121:135], yerr=err_b[121:135],
             fmt="s", label="L=16", capsize=2)
plt.legend(fontsize=15)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel("binder", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.show()


plt.errorbar(beta[136:150], binder[136:150], yerr=err_b[136:150],
             fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[151:165], binder[151:165], yerr=err_b[151:165],
             fmt="^", label="L=12", capsize=2)
plt.errorbar(beta[166:180], binder[166:180], yerr=err_b[166:180],
             fmt="s", label="L=16", capsize=2)
plt.legend(fontsize=15)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel("binder", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.show()
