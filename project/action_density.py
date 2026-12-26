import matplotlib.pyplot as plt
import pandas as pd


df = pd.read_csv("./phi4_results.csv")

beta = df.beta
density = df.action_density
density_err = df.action_density_err

plt.errorbar(beta[0:30], density[0:30], yerr=density_err[0:30],
             fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[31:60], density[31:60],
             yerr=density_err[31:60], fmt="^", label="L=12", capsize=2)
plt.errorbar(beta[61:90], density[61:90],
             yerr=density_err[61:90], fmt="s", label="L=16", capsize=2)
plt.legend(fontsize=15)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel("action density", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.savefig("density_h0.jpeg")
plt.show()


plt.errorbar(beta[91:105], density[91:105], yerr=density_err[91:105],
             fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[106:120], density[106:120],
             yerr=density_err[106:120], fmt="^", label="L=12", capsize=2)
plt.errorbar(beta[121:135], density[121:135],
             yerr=density_err[121:135], fmt="s", label="L=16", capsize=2)
plt.legend(fontsize=15)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel("action density", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.savefig("density_h1.jpeg")
plt.show()


plt.errorbar(beta[136:150], density[136:150], yerr=density_err[136:150],
             fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[151:165], density[151:165],
             yerr=density_err[151:165], fmt="^", label="L=12", capsize=2)
plt.errorbar(beta[166:180], density[166:180],
             yerr=density_err[166:180], fmt="s", label="L=16", capsize=2)
plt.legend(fontsize=15)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel("action density", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.savefig("density_h2.jpeg")
plt.show()
