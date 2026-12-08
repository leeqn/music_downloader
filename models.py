from dataclasses import dataclass
from pathlib import Path

@dataclass
class TrackMeta:
    """info"""

    url: str
    title: str

@dataclass
class DownloadedTrack:
    """result"""

    file_path: Path
    title: str
    performer: str
    duration: int