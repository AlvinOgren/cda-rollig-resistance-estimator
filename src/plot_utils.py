import matplotlib.pyplot as plt


def plotElevations(actualDist, actualElev, virtualCurves=None, title="Elevation Comparison"):
    """
    Plot actual elevation plus any number of virtual curves.
    virtualCurves: list of tuples (virtDist, virtElev, label, style, color)
    Each curve can have its own distance vector.
    """
    plt.figure(figsize=(12, 6))

    # Actual
    n = min(len(actualDist), len(actualElev))
    plt.plot(actualDist[:n], actualElev[:n], label="Actual elevation (GPX1)", color="tab:blue")

    # Virtual(s)
    if virtualCurves:
        for virtDist, virtElev, label, style, color in virtualCurves:
            # Trim this curve to its own common length
            m = min(len(virtDist), len(virtElev))
            virtDist = virtDist[:m]
            virtElev = virtElev[:m]

            # Align vertically to the actual start elevation
            offset = actualElev[0] - virtElev[0]
            virtAligned = [v + offset for v in virtElev]

            plt.plot(virtDist, virtAligned, style, label=label, color=color)

    plt.xlabel("Distance (m)")
    plt.ylabel("Elevation (m)")
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def plotElevationProfiles(distances, actualElev, virtualElev, title="Elevation Profiles"):
    """Plot actual vs virtual elevation profiles (align virtual to actual start)."""
    offset = actualElev[0] - virtualElev[0]
    virtualAligned = [v + offset for v in virtualElev]

    plt.figure(figsize=(10, 5))
    plt.plot(distances, actualElev, label="Actual elevation (GPX)")
    plt.plot(distances, virtualAligned, label="Virtual elevation (Chung)", linestyle="--")
    plt.xlabel("Distance (m)")
    plt.ylabel("Elevation (m)")
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.show()


def plotElevationAndPower(distances, actualElev, virtualElev, powers, title="Elevation + Power"):
    """Plot actual & virtual elevation profiles together with power (dual y-axis)."""
    # Align virtual elevation to actual start
    offset = actualElev[0] - virtualElev[0]
    virtualAligned = [v + offset for v in virtualElev]

    fig, ax1 = plt.subplots(figsize=(12, 6))

    # Left Y-axis → Elevation
    ax1.plot(distances, actualElev, label="Actual elevation (GPX)", color="tab:blue")
    ax1.plot(distances, virtualAligned, label="Virtual elevation (Chung)", linestyle="--", color="tab:orange")
    ax1.set_xlabel("Distance (m)")
    ax1.set_ylabel("Elevation (m)", color="tab:blue")
    ax1.tick_params(axis="y", labelcolor="tab:blue")
    ax1.grid(True)

    # Right Y-axis → Power
    ax2 = ax1.twinx()
    ax2.plot(distances, powers, label="Power (W)", color="tab:red", alpha=0.6)
    ax2.set_ylabel("Power (W)", color="tab:red")
    ax2.tick_params(axis="y", labelcolor="tab:red")

    # Legends from both axes
    lines, labels = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines + lines2, labels + labels2, loc="upper left")

    plt.title(title)
    plt.tight_layout()
    plt.show()


def plotElevationComparison(dist1, elev1, virtElev1, dist2, virtElev2, title="Elevation Comparison"):
    """Compare actual elevation (GPX1) vs virtual elevation (GPX1 + GPX2)."""
    # Align virtual profiles to actual GPX1 start
    offset1 = elev1[0] - virtElev1[0]
    virtElev1 = [v + offset1 for v in virtElev1]

    offset2 = elev1[0] - virtElev2[0]
    virtElev2 = [v + offset2 for v in virtElev2]

    plt.figure(figsize=(12, 6))
    plt.plot(dist1, elev1, label="Actual elevation (GPX1)", color="tab:blue")
    plt.plot(dist1, virtElev1, "--", label="Virtual elevation (GPX1)", color="tab:orange")
    plt.plot(dist2, virtElev2, "--", label="Virtual elevation (GPX2)", color="tab:green")

    plt.xlabel("Distance (m)")
    plt.ylabel("Elevation (m)")
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def plotResiduals(dist, actualElev, virtElev, label):
    # Ensure equal lengths
    n = min(len(dist), len(actualElev), len(virtElev))
    dist = dist[:n]
    actualElev = actualElev[:n]
    virtElev = virtElev[:n]

    # Align offset
    offset = actualElev[0] - virtElev[0]
    virtAligned = [v + offset for v in virtElev]

    # Residuals
    residuals = [a - v for a, v in zip(actualElev, virtAligned)]

    import matplotlib.pyplot as plt
    plt.figure(figsize=(12, 4))
    plt.plot(dist, residuals, label=label)
    plt.axhline(0, color="black", linestyle="--", linewidth=0.8)
    plt.xlabel("Distance (m)")
    plt.ylabel("Residual (m)")
    plt.title("Residuals (Actual − Virtual)")
    plt.legend()
    plt.grid(True)
    plt.show()
