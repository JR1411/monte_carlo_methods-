import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("./phi4_results.csv")


def critical_beta(df, h):

    data = df[np.isclose(df["h"], h)].copy()

    data["chi_abs"] = (
        data["chi_M"]
        - data["L"]**2 * (data["abs_M"]**2 - data["M"]**2)
    )

    L_values = []
    beta_peaks = []

    for L, group in data.groupby("L"):

        group = group.sort_values("beta")
        idx = group["chi_abs"].idxmax()

        # Ignore peaks at boundaries
        if idx in (group.index[0], group.index[-1]):
            print(f"L={L}: peak at boundary, skipping")
            continue

        beta_peak = group.loc[idx, "beta"]

        L_values.append(L)
        beta_peaks.append(beta_peak)

    if len(L_values) < 3:
        print(f"h={h}: Not enough valid peaks for scaling.")
        return np.nan, np.nan

    # Finite-size scaling: beta_peak = beta_c + a/L
    x = 1.0 / np.asarray(L_values)
    y = np.asarray(beta_peaks)

    # Fit with covariance matrix
    coefficients, covariance = np.polyfit(
        x, y, 1, cov=True
    )

    a, beta_c = coefficients

    # Error of beta_c from fit covariance
    beta_c_error = np.sqrt(covariance[1, 1])

    # Plot
    plt.figure(figsize=(8, 5))

    plt.scatter(x, y, label="Monte Carlo")

    x_fit = np.linspace(0, x.max(), 100)

    plt.plot(
        x_fit,
        beta_c + a*x_fit,
        label="Scaling fit"
    )

    plt.xlabel(r"$1/L$", fontsize=15)
    plt.ylabel(r"$\beta_{\mathrm{peak}}$", fontsize=15)

    plt.legend(fontsize=15)
    plt.grid(alpha=0.3)
    plt.tick_params("both", labelsize=15)

    plt.title(
        rf"$\beta_c = {beta_c:.5f} \pm {beta_c_error:.5f}$",
        fontsize=15
    )

    plt.show()

    return beta_c, beta_c_error


h_vals = [0, 0.1, 0.2]

critical_betas = np.array([
    critical_beta(df, h)
    for h in h_vals
])

print("\nResults:")

for h, (beta_c, error) in zip(h_vals, critical_betas):
    label = "critical" if np.isclose(h, 0) else "pseudocritical"

    print(
        f"h = {h:.1f}: "
        f"{label} beta = {beta_c:.5f} ± {error:.5f}"
    )
