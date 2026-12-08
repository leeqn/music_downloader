import argparse
from pathlib import Path

from providers import get_provider


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Консольный загрузчик треков и плейлистов"
    )
    parser.add_argument(
        "url",
        nargs="?",
        help="Ссылка на трек или плейлист (если не указана, запросится интерактивно)",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("downloads"),
        help="Папка для сохранения (по умолчанию: ./downloads)",
    )
    parser.add_argument(
        "-l",
        "--limit",
        type=int,
        default=None,
        help="Максимальное количество треков из плейлиста",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    url = args.url or input("Вставьте ссылку на трек или плейлист: ").strip()

    if not url:
        print("❌ Ссылка не указана.")
        return

    try:
        provider = get_provider(url)
    except ValueError as e:
        print(f"❌ {e}")
        return

    print("🔍 Получаю список треков...")
    try:
        tracks = provider.extract_tracks(url)
    except Exception as e:
        print(f"❌ Ошибка при разборе ссылки: {e}")
        return

    if not tracks:
        print("❌ Треки не найдены.")
        return

    if args.limit and len(tracks) > args.limit:
        tracks = tracks[: args.limit]

    total = len(tracks)
    print(f"📋 Найдено треков: {total}. Сохраняю в папку: {args.output.resolve()}\n")

    for idx, track in enumerate(tracks, start=1):
        print(f"[{idx}/{total}] Скачиваю: {track.title}...")
        try:
            result = provider.download_track(track.url, args.output)
            if result:
                print(f"   ✅ Готово: {result.file_path.name}")
            else:
                print(f"   ⚠️ Не удалось сохранить файл для: {track.title}")
        except Exception as e:
            print(f"   ❌ Ошибка загрузки: {e}")

    print("\n🎉 Загрузка завершена.")


if __name__ == "__main__":
    main()