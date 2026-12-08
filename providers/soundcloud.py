from pathlib import Path
import yt_dlp

from models import DownloadedTrack, TrackMeta
from providers.base import BaseMusicProvider


class SoundCloudProvider(BaseMusicProvider):

    @classmethod
    def can_handle(cls, url: str) -> bool:
        return "soundcloud.com" in url.lower()

    def extract_tracks(self, url: str) -> list[TrackMeta]:
        ydl_opts = {
            "extract_flat": True,
            "quiet": True,
            "no_warnings": True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)

            if "entries" in info:
                tracks = []
                for entry in info["entries"]:
                    if not entry:
                        continue
                    track_url = entry.get("url") or entry.get("webpage_url")
                    if track_url:
                        tracks.append(
                            TrackMeta(
                                url=track_url,
                                title=entry.get("title", "Без названия"),
                            )
                        )
                return tracks

            return [
                TrackMeta(
                    url=info.get("webpage_url", url),
                    title=info.get("title", "Без названия"),
                )
            ]

    def download_track(
        self, track_url: str, output_dir: Path
    ) -> DownloadedTrack | None:
        output_dir.mkdir(parents=True, exist_ok=True)

        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": str(output_dir / "%(uploader)s - %(title)s.%(ext)s"),
            "windowsfilenames": True,
            "writethumbnail": True,
            "quiet": True,
            "no_warnings": True,
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                },
                {
                    "key": "FFmpegThumbnailsConvertor",
                    "format": "jpg",
                },
                {
                    "key": "EmbedThumbnail"
                },
                {"key": "FFmpegMetadata"},
            ],
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(track_url, download=True)
            raw_path = Path(ydl.prepare_filename(info))
            mp3_path = raw_path.with_suffix(".mp3")

            if not mp3_path.exists():
                return None

            return DownloadedTrack(
                file_path=mp3_path,
                title=info.get("track") or info.get("title") or "Unknown Track",
                performer=info.get("artist") or info.get("uploader") or "SoundCloud",
                duration=int(info.get("duration") or 0),
            )