from providers.base import BaseMusicProvider
from providers.soundcloud import SoundCloudProvider

PROVIDERS: list[type[BaseMusicProvider]] = [
    SoundCloudProvider,
    # Сюда в будущем добавляются: YouTubeProvider, BandcampProvider и т.д.
]


def get_provider(url: str) -> BaseMusicProvider:
    """Подбирает и инициализирует подходящий провайдер под переданный URL."""
    for provider_cls in PROVIDERS:
        if provider_cls.can_handle(url):
            return provider_cls()
    raise ValueError(f"Нет доступного провайдера для ссылки: {url}")