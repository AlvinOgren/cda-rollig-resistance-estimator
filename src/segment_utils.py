import gpxpy
import json
from pathlib import Path
from geopy.distance import geodesic


def loadGpx(gpxFile: Path):
    """Load GPX file and return parsed object."""
    with open(gpxFile, "r") as f:
        return gpxpy.parse(f)


def loadSegment(segmentFile: Path) -> dict:
    """Load segment definition from JSON."""
    with open(segmentFile, "r") as f:
        return json.load(f)


def saveSegment(segment: dict, segmentFile: Path):
    """Save segment definition to JSON."""
    with open(segmentFile, "w") as f:
        json.dump(segment, f, indent=2)


def listGpxFiles(folder: Path):
    """Return all GPX files in a folder."""
    return list(folder.glob("*.gpx"))


def listSegmentFiles(folder: Path):
    """Return all JSON segment files in a folder."""
    return list(folder.glob("*.json"))

def findSegmentTime(gpx, segmentStart, segmentEnd, toleranceMeters=20):
    """Find the time in seconds between segment start and end."""
    startTime, endTime = None, None
    for track in gpx.tracks:
        for seg in track.segments:
            for point in seg.points:
                pos = (point.latitude, point.longitude)

                if startTime is None and geodesic(pos, segmentStart).meters < toleranceMeters:
                    startTime = point.time

                if startTime and endTime is None and geodesic(pos, segmentEnd).meters < toleranceMeters:
                    endTime = point.time

    if startTime and endTime:
        return (endTime - startTime).total_seconds()
    return None


def extractSegmentPoints(gpx, segmentStart, segmentEnd, toleranceMeters=20):
    """Return only the GPX points between segmentStart and segmentEnd."""
    inSegment = False
    segmentPoints = []

    for track in gpx.tracks:
        for seg in track.segments:
            for point in seg.points:
                pos = (point.latitude, point.longitude)

                if not inSegment and geodesic(pos, segmentStart).meters < toleranceMeters:
                    inSegment = True  # found start

                if inSegment:
                    segmentPoints.append(point)

                if inSegment and geodesic(pos, segmentEnd).meters < toleranceMeters:
                    return segmentPoints  # stop when we hit end

    return segmentPoints
