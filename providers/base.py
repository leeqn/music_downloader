from abc import ABC, abstractmethod
from pathlib import Path

from models import DownloadedTrack, TrackMeta


class BaseMusicProvider(ABC):

    @classmethod
    @abstractmethod
    def can_handle(cls, url: str) -> bool:
        raise NotImplementedError

    @abstractmethod
    def extract_tracks(self, url: str) -> list[TrackMeta]:
        """returns track list"""
        raise NotImplementedError

    @abstractmethod
    def download_track(
        self, track_url: str, output_dir: Path
    ) -> DownloadedTrack | None:
        """makes output_dir and returns track info"""
        raise NotImplementedError