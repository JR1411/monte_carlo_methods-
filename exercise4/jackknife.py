import numpy as np


def jackknife_estimation(func, data, jkn):

    data = np.asarray(data)

    N = len(data)
    K = jkn

    if K < 2 or K > N:
        raise ValueError("Invalid number of blocks")

    Nb = N // K

    # Keep equally sized blocks
    data = data[:K * Nb]

    # Observable of complete dataset
    theta_hat = func(data)

    theta = []

    for k in range(K):

        # Remove block k
        sample = np.concatenate([
            data[:k * Nb],
            data[(k + 1) * Nb:]
        ], axis=0)

        theta.append(func(sample))

    theta = np.array(theta)

    # Jackknife average
    theta_tilde = np.mean(theta)

    # Statistical error
    error = np.sqrt(
        (K - 1) / K *
        np.sum((theta - theta_tilde)**2)
    )

    # Bias correction
    mean = K * theta_hat - (K - 1) * theta_tilde

    return mean, error
