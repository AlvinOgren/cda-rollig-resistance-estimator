from geopy.distance import geodesic


def _extractPower(point) -> float | None:
    """Try to read power (W) from GPX extensions."""
    p = None
    if getattr(point, "extensions", None):
        for ext in point.extensions:
            for el in ext.iter():
                tag = (el.tag or "").lower()
                if tag.endswith("power"):
                    try:
                        p = float(el.text)
                    except (TypeError, ValueError):
                        pass
    return p


def getProfileWithPowerFromPoints(points):
    """
    Build aligned arrays: distances (m), elevations (m), speeds (m/s),
    times (s), powers (W) for a sequence of GPX points.
    """
    distances, elevations, speeds, times, powers = [], [], [], [], []

    if not points:
        return distances, elevations, speeds, times, powers

    totalDistance = 0.0
    startTime = points[0].time
    lastPoint = points[0]
    lastPower = None

    for i, point in enumerate(points):
        if i > 0:
            # Distance step
            stepDist = geodesic(
                (lastPoint.latitude, lastPoint.longitude),
                (point.latitude, point.longitude),
            ).meters
            totalDistance += stepDist

            # Time step
            dt = (point.time - lastPoint.time).total_seconds() if point.time and lastPoint.time else 0.0
            speed = stepDist / dt if dt > 0 else 0.0
        else:
            stepDist = 0.0
            speed = 0.0

        # Power (from GPX extensions)
        power = _extractPower(point)
        if power is None:
            power = lastPower if lastPower is not None else 0.0

        # Append aligned values
        distances.append(totalDistance)
        elevations.append(point.elevation)
        speeds.append(speed)
        times.append((point.time - startTime).total_seconds() if point.time else 0.0)
        powers.append(power)

        lastPoint = point
        lastPower = power

    # ✅ Guarantee all arrays are the same length
    n = min(len(distances), len(elevations), len(speeds), len(times), len(powers))
    return (
        distances[:n],
        elevations[:n],
        speeds[:n],
        times[:n],
        powers[:n],
    )


def computeVirtualElevation(distances, speeds, times, powers,
                            mass=75.0, crr=0.005,
                            cda=0.30, rho=1.226,
                            eta=0.975, windSpeed=0.0):
    """Virtual elevation via discrete energy balance (Chung method form)."""
    g = 9.81
    ve = [0.0]  # same length as distances at the end

    for i in range(1, len(distances)):
        dt = times[i] - times[i - 1]
        ds = distances[i] - distances[i - 1]

        if dt <= 0 or ds < 0:
            ve.append(ve[-1])
            continue

        v = speeds[i]
        vPrev = speeds[i - 1]
        vAir = max(0.0, v - windSpeed)

        # Resistive forces
        fRoll = crr * mass * g
        fAero = 0.5 * rho * cda * (vAir ** 2)

        # Work/energy terms
        work = eta * powers[i] * dt
        eRoll = fRoll * ds
        eAero = fAero * ds
        eKin = 0.5 * mass * (v**2 - vPrev**2)

        # Convert to height change
        dh = (work - eRoll - eAero - eKin) / (mass * g)
        ve.append(ve[-1] + dh)

    # ensure same length as distances
    return ve[:len(distances)]