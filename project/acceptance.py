import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("./phi4_results.csv")

beta = df.beta
acceptance = df.acceptance

plt.plot(beta[0:30], acceptance[0:30], "o", label="L=8")
plt.plot(beta[31:60], acceptance[31:60], "o", label="L=12")
plt.plot(beta[61:90], acceptance[61:90], "o", label="L=16")
plt.axhline(0.5, 0, beta.max(), color="red", label="target acceptance")
plt.legend(fontsize=15)
plt.xlabel("beta", fontsize=15)
plt.ylabel("acceptance", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.show()


plt.plot(beta[91:105], acceptance[91:105], "o", label="L=8")
plt.plot(beta[106:120], acceptance[106:120], "o", label="L=12")
plt.plot(beta[121:135], acceptance[121:135], "o", label="L=16")
plt.axhline(0.5, 0, beta.max(), color="red", label="target acceptance")
plt.legend(fontsize=15)
plt.xlabel("beta", fontsize=15)
plt.ylabel("acceptance", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.show()


plt.plot(beta[136:150], acceptance[136:150], "o", label="L=8")
plt.plot(beta[151:165], acceptance[151:165], "o", label="L=12")
plt.plot(beta[166:180], acceptance[166:180], "o", label="L=16")
plt.axhline(0.5, 0, beta.max(), color="red", label="target acceptance")
plt.legend(fontsize=15)
plt.xlabel("beta", fontsize=15)
plt.ylabel("acceptance", fontsize=15)
plt.tick_params("both", labelsize=15)
plt.show()
