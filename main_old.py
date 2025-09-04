from pathlib import Path
from file_handler import loadGpx, loadSegment
from segment_utils import extractSegmentPoints, findSegmentTime
from gpx_utils import getProfileWithPowerFromPoints, computeVirtualElevation
from plot_utils import plotElevationProfiles, plotElevationAndPower, plotElevationComparison


# for single file
def main():
    gpxFile = Path("gpx-files/gpx1.gpx")
    segmentFile = Path("segments/bridge-to-tomatos.json")

    gpx = loadGpx(gpxFile)
    segment = loadSegment(segmentFile)

    segmentStart = tuple(segment["start"])
    segmentEnd = tuple(segment["end"])

    # Optional: segment time
    segmentTime = findSegmentTime(gpx, segmentStart, segmentEnd)
    if segmentTime:
        print(f"Segment '{segment['name']}' time: {round(segmentTime)} seconds")

    # Extract only the segment slice
    segmentPoints = extractSegmentPoints(gpx, segmentStart, segmentEnd)
    if not segmentPoints:
        print(f"Segment '{segment['name']}' not found in GPX.")
        return

    distances, elevations, speeds, times, powers = getProfileWithPowerFromPoints(segmentPoints)
    virtualElev = computeVirtualElevation(distances, speeds, times, powers)

    print(f"Segment '{segment['name']}' length: {distances[-1]:.1f} m, time: {times[-1]:.1f} s")

    
    plotElevationProfiles(distances, elevations, virtualElev,
                        title=f"Elevation Profiles - {segment['name']}")

    #plotElevationAndPower(distances, elevations, virtualElev, powers,
    #                  title=f"Elevation + Power - {segment['name']}")
