import csv
import numpy as np
from numba import njit

# important parameters
M2 = -1.0
LAM = 6.0
SEED = 42
N_BLOCKS = 30  # number of jackknife blocks


# potential function

@njit
def potential(phi, h):
    return h * phi + 0.5 * M2 * phi**2 + LAM / 24 * phi**4


# action S (without beta), periodic boundary conditions
# the configurations are sampled with the weight exp(-beta * S)

@njit
def action(phi, h):
    L = phi.shape[0]
    S = 0.0
    for i in range(L):
        for j in range(L):
            dx = phi[i, j] - phi[(i + 1) % L, j]
            dy = phi[i, j] - phi[i, (j + 1) % L]
            S += 0.5 * (dx**2 + dy**2) + potential(phi[i, j], h)
    return S


# metropolis simulation

@njit
def metropolis_sweep(phi, beta, h, step):
    L = phi.shape[0]
    accepted = 0

    # local updates
    for _ in range(L**2):
        i = np.random.randint(L)
        j = np.random.randint(L)

        old = phi[i, j]
        new = old + np.random.uniform(-step, step)

        neighbors = (phi[(i + 1) % L, j] + phi[(i - 1) % L, j] +
                     phi[i, (j + 1) % L] + phi[i, (j - 1) % L])

        delta_kinetic = 2 * (new**2 - old**2) - (new - old) * neighbors
        delta_S = beta * (delta_kinetic +
                          potential(new, h) - potential(old, h))

        if delta_S <= 0 or np.random.random() < np.exp(-delta_S):
            phi[i, j] = new
            accepted += 1

    return accepted / L**2


@njit
def run_chain(L, beta, h, thermal, measurement, thin, seed):
    np.random.seed(seed)
    phi = np.random.normal(0, 0.5, (L, L))
    step = 1.0

    for sweep in range(thermal):
        acceptance = metropolis_sweep(phi, beta, h, step)

        # adjust the step size in the first half of the thermalization only
        if sweep < thermal // 2:
            if acceptance > 0.55:
                step *= 1.01
            elif acceptance < 0.45:
                step *= 0.99

    M = np.empty(measurement)
    S = np.empty(measurement)
    accepted = 0.0

    for k in range(measurement):
        for _ in range(thin):
            accepted += metropolis_sweep(phi, beta, h, step)
        M[k] = np.mean(phi)
        S[k] = action(phi, h) / L**2

    return M, S, accepted / (measurement * thin), step


# observables, calculated from the time series of M and S/L^2

def observables(M, S, L, beta):
    abs_M = np.mean(np.abs(M))
    M_2 = np.mean(M**2)

    return {
        "M": np.mean(M),
        "abs_M": abs_M,
        # eq. (24): L^2 (<M^2> - <|M|>^2), use this one for h = 0
        "chi_abs": L**2 * (M_2 - abs_M**2),
        # L^2 (<M^2> - <M>^2), this is what the old plots show
        "chi_M": L**2 * (M_2 - np.mean(M)**2),
        "binder": 1 - np.mean(M**4) / (3 * M_2**2),
        "action_density": np.mean(S),              # S / L^2
        "beta_action_density": beta * np.mean(S),  # what the old plots show
    }


# blocked jackknife
# The data are cut into n_blocks blocks. Each block is left out once and all
# observables are calculated again from the remaining data. The blocks have to
# be much longer than the autocorrelation time.

def jackknife(M, S, L, beta, n_blocks=N_BLOCKS):
    block = len(M) // n_blocks
    M = M[:n_blocks * block]
    S = S[:n_blocks * block]

    samples = []
    for k in range(n_blocks):
        keep = np.ones(len(M), dtype=bool)
        keep[k * block:(k + 1) * block] = False
        samples.append(observables(M[keep], S[keep], L, beta))

    errors = {}
    for name in samples[0]:
        x = np.array([sample[name] for sample in samples])
        errors[name + "_err"] = np.sqrt(
            (n_blocks - 1) / n_blocks * np.sum((x - np.mean(x))**2))
    return errors


def simulate(L, beta, h, seed, thermal=5000, measurement=12000, thin=5):
    M, S, acceptance, step = run_chain(L, beta, h, thermal, measurement,
                                       thin, seed)
    return {
        **observables(M, S, L, beta),
        **jackknife(M, S, L, beta),
        "acceptance": acceptance,
        "step": step,
    }


sizes = [8, 12, 16]

# h = 0 needs larger betas (transition near 1.3) and a finer grid there
betas = {
    0.0: np.concatenate([np.arange(0.2, 1.1, 0.1),
                         np.arange(1.1, 1.6001, 0.025)]),
    0.1: np.linspace(0.2, 1.2, 15),
    0.2: np.linspace(0.2, 1.2, 15),
}


def scan(betas, sizes):
    rows = []
    seed = SEED
    for h in betas:
        for L in sizes:
            for beta in betas[h]:
                seed += 1
                obs = simulate(L, beta, h, seed)
                rows.append({"h": h, "L": L, "beta": round(float(beta), 4),
                             **obs})
                print(f"h={h:.1f}, L={L}, beta={beta:.3f}, "
                      f"accept={obs['acceptance']:.2f}")
    return rows


def save_results_csv(rows, filename="phi4_results.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    rows = scan(betas, sizes)
    save_results_csv(rows)

    print("\nPeaks of the susceptibility")
    for h in betas:
        key = "chi_abs" if h == 0 else "chi_M"
        for L in sizes:
            sel = [r for r in rows if r["h"] == h and r["L"] == L]
            best = max(sel, key=lambda r: r[key])
            print(f"h={h:.1f}, L={L}: {key} = {best[key]:.2f} "
                  f"+- {best[key + '_err']:.2f} "
                  f"at beta = {best['beta']:.3f}")
