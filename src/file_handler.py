import gpxpy
import json
from pathlib import Path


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