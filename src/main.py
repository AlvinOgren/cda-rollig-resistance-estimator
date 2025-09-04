from pathlib import Path
from file_handler import loadGpx, loadSegment
from segment_utils import extractSegmentPoints
from gpx_utils import getProfileWithPowerFromPoints, computeVirtualElevation
from plot_utils import plotElevations, plotResiduals
from chung_utils import estimateCdA, aeroPowerDifference


def main():
    # Input files
    gpxFile1 = Path("gpx_files/gpx1.gpx")
    gpxFile2 = Path("gpx_files/gpx2.gpx")
    segmentFile = Path("segments/ykorset_till_tkorset.json")

    # Load GPX + segment
    gpx1 = loadGpx(gpxFile1)
    gpx2 = loadGpx(gpxFile2)
    segment = loadSegment(segmentFile)

    segmentStart = tuple(segment["start"])
    segmentEnd = tuple(segment["end"])

    # Extract only segment slices
    segPoints1 = extractSegmentPoints(gpx1, segmentStart, segmentEnd)
    segPoints2 = extractSegmentPoints(gpx2, segmentStart, segmentEnd)

    if not segPoints1 or not segPoints2:
        print("Segment not found in one of the GPX files.")
        return

    # Profiles for GPX1
    dist1, elev1, speeds1, times1, power1 = getProfileWithPowerFromPoints(segPoints1)
    # Profiles for GPX2
    dist2, elev2, speeds2, times2, power2 = getProfileWithPowerFromPoints(segPoints2)

    # Estimate CdA and compute fitted virtual elevation for both
    best_cda1, error1, virt1_fit = estimateCdA(dist1, elev1, speeds1, times1, power1)
    best_cda2, error2, virt2_fit = estimateCdA(dist2, elev2, speeds2, times2, power2)

    # Print quick comparison
    print(f"GPX1: length {dist1[-1]:.1f} m, time {times1[-1]:.1f} s, CdA {best_cda1:.3f}")
    print(f"GPX2: length {dist2[-1]:.1f} m, time {times2[-1]:.1f} s, CdA {best_cda2:.3f}")

    # Aerodynamic power difference
    avg_diff = aeroPowerDifference(speeds1, best_cda1, best_cda2)
    print(f"Average drag power difference (GPX1 vs GPX2): {avg_diff:.2f} W")

    # Plot actual vs virtual curves
    plotElevations(
        dist1, elev1,
        virtualCurves=[
            (dist1, virt1_fit, f"Virtual GPX1 (CdA={best_cda1:.3f})", "--", "tab:orange"),
            (dist2, virt2_fit, f"Virtual GPX2 (CdA={best_cda2:.3f})", "--", "tab:green"),
        ],
        title=f"Elevation Fit with Tuned CdA - {segment['name']}"
    )

    plotResiduals(dist1, elev1, virt1_fit, f"GPX1 (CdA={best_cda1:.3f})")
    plotResiduals(dist2, elev1, virt2_fit[:len(elev1)], f"GPX2 (CdA={best_cda2:.3f})")






if __name__ == "__main__":
    main()