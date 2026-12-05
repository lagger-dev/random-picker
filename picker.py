"""random-picker: выбирает случайную строку из списка или файла.

Примеры:
    python picker.py Аня Боря Вика
    python picker.py -f names.txt
    python picker.py -f names.txt -n 3          # без повторов, три победителя
"""
import argparse
import random
import sys


def load_items(args):
    items = list(args.items)
    if args.file:
        try:
            with open(args.file, encoding="utf-8") as f:
                items += [line.strip() for line in f if line.strip()]
        except OSError as e:
            sys.exit(f"Не получилось открыть файл: {e}")
    return [x for x in items if x]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Выбирает случайную строку из списка или файла")
    parser.add_argument("items", nargs="*", help="варианты через пробел")
    parser.add_argument("-f", "--file", help="файл, одна строка на вариант")
    parser.add_argument("-n", "--count", type=int, default=1, help="сколько выбрать без повторов")
    args = parser.parse_args(argv)

    items = load_items(args)
    if not items:
        sys.exit("Нет вариантов. Напиши их через пробел или укажи файл через -f.")
    if not 1 <= args.count <= len(items):
        sys.exit(f"-n должно быть от 1 до {len(items)}.")

    for winner in random.sample(items, args.count):
        print(winner)


if __name__ == "__main__":
    main()
