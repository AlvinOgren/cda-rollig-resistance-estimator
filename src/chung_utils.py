import numpy as np
from gpx_utils import computeVirtualElevation


def rmse(actual, virtual):
    """Root mean square error between actual and virtual (with best-fit offset)."""
    # Align virtual by offset
    offset = np.mean(np.array(actual) - np.array(virtual))
    virtual_shifted = [v + offset for v in virtual]
    return np.sqrt(np.mean((np.array(actual) - np.array(virtual_shifted))**2))


def estimateCdA(distances, elevations, speeds, times, powers,
                mass=75.0, crr=0.005, rho=1.226, eta=0.975,
                cda_min=0.20, cda_max=0.40, step=0.005):
    """Estimate CdA by sweeping through a range and minimizing RMSE."""
    best_cda = None
    best_error = float("inf")
    best_virtual = None

    for cda in np.arange(cda_min, cda_max, step):
        virtElev = computeVirtualElevation(distances, speeds, times, powers,
                                           mass=mass, crr=crr, cda=cda, rho=rho, eta=eta)
        error = rmse(elevations, virtElev)
        if error < best_error:
            best_error = error
            best_cda = cda
            best_virtual = virtElev

    return best_cda, best_error, best_virtual


def aeroPowerDifference(speeds, cda1, cda2, rho=1.226):
    """
    Compute the average aerodynamic power difference (W) between two CdAs
    across a sequence of speeds (m/s).

    speeds : list[float]  # speeds in m/s
    cda1, cda2 : float    # drag areas in m²
    rho : float           # air density (default 1.226 kg/m³)

    Returns
    -------
    avg_diff : float
        Average difference in aero power (W), positive if cda1 > cda2.
    """
    if not speeds:
        return 0.0

    diffs = [
        0.5 * rho * (cda1 - cda2) * (v ** 3)
        for v in speeds
    ]
    return sum(diffs) / len(diffs)
