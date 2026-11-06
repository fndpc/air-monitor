
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

CONVERTER = ROOT / "tools" / "font2bitmap.py"
SOURCE = ROOT / "static"
OUTPUT = ROOT / "generated_fonts"

# Файл TTF, размер, имя выходного модуля
FONTS = [
    ("Manrope-ExtraBold.ttf", 72, "manrope_extrabold_72"),
    ("Manrope-Bold.ttf", 32, "manrope_bold_32"),
    ("Manrope-Medium.ttf", 18, "manrope_medium_18"),
    ("Manrope-Medium.ttf", 22, "manrope_medium_22"),
    ("Manrope-SemiBold.ttf", 16, "manrope_semibold_16"),
]

# Кириллица, латиница, цифры и необходимые знаки
CHARACTERS = (
    " "
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "abcdefghijklmnopqrstuvwxyz"
    "0123456789"
    ".-%°"
)

def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)

    if not CONVERTER.exists():
        raise FileNotFoundError(f"Не найден конвертер: {CONVERTER}")

    for filename, size, module_name in FONTS:
        font_path = SOURCE / filename
        output_path = OUTPUT / f"{module_name}.py"

        if not font_path.exists():
            raise FileNotFoundError(f"Не найден шрифт: {font_path}")

        print(f"Создаём {module_name}.py ({size}px)")

        result = subprocess.run(
            [
                sys.executable,
                str(CONVERTER),
                str(font_path),
                str(size),
                "--string",
                CHARACTERS,
            ],
            capture_output=True,
            text=True,
        )

        if result.returncode != 0:
            print(result.stderr)
            raise RuntimeError(f"Ошибка конвертации: {filename}")

        output_path.write_text(result.stdout, encoding="utf-8")

        print(f"Готово: {output_path}")

    print("\nВсе шрифты успешно созданы.")

if __name__ == "__main__":
    main()
