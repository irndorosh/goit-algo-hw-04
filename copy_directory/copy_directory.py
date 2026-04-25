import argparse
import shutil
from pathlib import Path


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Рекурсивне копіювання та сортування файлів за розширенням."
    )
    parser.add_argument("source", type=Path, help="Шлях до вихідної директорії")
    parser.add_argument(
        "destination",
        type=Path,
        nargs="?",
        default=Path("dist"),
        help="Шлях до директорії призначення (за замовчуванням 'dist')",
    )
    return parser.parse_args()


def recursive_copy(source_dir: Path, dest_dir: Path):
    try:
        dest_dir.mkdir(parents=True, exist_ok=True)

        for item in source_dir.iterdir():
            try:
                if item.is_dir():
                    recursive_copy(item, dest_dir)
                elif item.is_file():
                    copy_file_by_extension(item, dest_dir)
            except (PermissionError, OSError) as e:
                print(f"Помилка при обробці {item}: {e}")

    except PermissionError:
        print(f"Відмовлено в доступі до директорії: {source_dir}")
    except Exception as e:
        print(f"Виникла непередбачувана помилка: {e}")


def copy_file_by_extension(file_path: Path, dest_root: Path):
    extension = file_path.suffix[1:].lower() if file_path.suffix else "no_extension"

    target_folder = dest_root / extension
    target_folder.mkdir(parents=True, exist_ok=True)

    target_path = target_folder / file_path.name

    shutil.copy2(file_path, target_path)
    print(f"Скопійовано: {file_path.name} -> {target_folder.name}/")


def main():
    args = parse_arguments()

    if not args.source.exists() or not args.source.is_dir():
        print(f"Помилка: Вихідний шлях '{args.source}' не існує або не є директорією.")
        return

    print(f"Починаємо копіювання з '{args.source}' до '{args.destination}'...")
    recursive_copy(args.source, args.destination)
    print("Завершено!")


if __name__ == "__main__":
    main()
