import numpy as np
import matplotlib.pyplot as plt


def langevin_steps(x, dt, rng):

    eta = rng.normal(0, 1, size=np.shape(x))

    dS = x - 2/x

    x_new = x - dt*dS + np.sqrt(2*dt) * eta

    return abs(x_new)


def simulation(dt=0.001, N=100000, seed=42):
    rng = np.random.default_rng(seed)

    x = np.zeros(N)
    x[0] = 2.0

    for i in range(N-1):
        x[i+1] = langevin_steps(x[i], dt, rng)

    tau = np.arange(N) * dt

    return tau, x


tau, x = simulation()


therm = int(10/0.001)

data = x[therm:]


exact_mean = 2 * np.sqrt(2/np.pi)

exakt_var = (3 * np.pi - 8) / np.pi


def blocked_jackknife(data, blocksize):

    B = len(data)//blocksize

    if B < 2:
        raise ValueError("At least two blocks required")

    data = data[:B*blocksize]
    blocks = data.reshape(B, blocksize)

    s1 = np.sum(blocks, axis=1)
    s2 = np.sum(blocks**2, axis=1)

    N = len(data)

    mean = np.mean(data)
    variance = np.var(data)

    # Delete one block
    mean_jk = (np.sum(s1)-s1)/(N-blocksize)

    mean2_jk = (np.sum(s2)-s2)/(N-blocksize)

    var_jk = mean2_jk - mean_jk**2

    # Jackknife errors
    mean_err = np.sqrt(
        (B-1)/B*np.sum(
            (mean_jk-np.mean(mean_jk))**2
        )
    )

    var_err = np.sqrt(
        (B-1)/B*np.sum(
            (var_jk-np.mean(var_jk))**2
        )
    )

    return mean, mean_err, variance, var_err


mean, mean_err, var, var_err = blocked_jackknife(
    data, blocksize=10000
)

print(f"Mean:     {mean:.6f} +/- {mean_err:.6f}")
print(f"Variance: {var:.6f} +/- {var_err:.6f}")

print("Exact mean:", 2*np.sqrt(2/np.pi))
print("Exact variance:", 3-8/np.pi)


def thermalization(dt=0.001, Nr=10000, tau_max=10):

    rng = np.random.default_rng(42)

    N = int(tau_max/dt) + 1

    x = np.full(Nr, 2.0)

    means = np.zeros(N)
    errors = np.zeros(N)

    for i in range(N):

        means[i] = np.mean(x)

        errors[i] = np.std(x, ddof=1)/np.sqrt(Nr)

        if i < N-1:
            x = langevin_steps(x, dt, rng)

    tau = np.arange(N)*dt

    return tau, means, errors


tau, means, errors = thermalization()

plt.plot(tau, means, label="Langevin", color="orange")
plt.fill_between(tau, means-errors, means+errors,)
plt.axhline(exact_mean, linestyle="--", label="Exact mean")
plt.xlabel(r"$\tau$")
plt.ylabel(r"$\langle x(\tau)\rangle$")
plt.legend()
plt.show()
