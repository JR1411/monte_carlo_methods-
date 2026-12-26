import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("./phi4_results.csv")

beta = df.beta
chi_m = df.chi_M
chi_m_err = df.chi_M_err


plt.errorbar(beta[0:30], chi_m[0:30], yerr=chi_m_err[0:30],
             fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[31:60], chi_m[31:60], yerr=chi_m_err[31:60],
             label="L=12", fmt="^", capsize=2)
plt.errorbar(beta[61:90], chi_m[61:90], yerr=chi_m_err[61:90],
             label="L=16", fmt="s", capsize=2)
plt.legend(fontsize=15)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel(r"$\chi_M$", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.show()


plt.errorbar(beta[91:105], chi_m[91:105], yerr=chi_m_err[91:105],
             fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[106:120], chi_m[106:120], yerr=chi_m_err[106:120],
             label="L=12", fmt="^", capsize=2)
plt.errorbar(beta[121:135], chi_m[121:135], yerr=chi_m_err[121:135],
             label="L=16", fmt="s", capsize=2)
plt.legend(fontsize=15)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel(r"$\chi_M$", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.show()


plt.errorbar(beta[136:150], chi_m[136:150], yerr=chi_m_err[136:150],
             fmt="o", label="L=8", capsize=2)
plt.errorbar(beta[151:165], chi_m[151:165], yerr=chi_m_err[151:165],
             label="L=12", fmt="^", capsize=2)
plt.errorbar(beta[166:180], chi_m[166:180], yerr=chi_m_err[166:180],
             label="L=16", fmt="s", capsize=2)
plt.legend(fontsize=15)
plt.xlabel(r"$\beta$", fontsize=15)
plt.ylabel(r"$\chi_M$", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.show()
