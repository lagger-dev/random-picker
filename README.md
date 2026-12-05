# random-picker

Выбирает случайного победителя из списка: для розыгрышей, жеребьёвки, решения, кому идти за кофе. Варианты пишутся через пробел или берутся из файла. Только стандартная библиотека Python.

## Как запустить

```bash
git clone https://github.com/lagger-dev/random-picker.git
cd random-picker
python picker.py Аня Боря Вика
```

Из файла, одна строка на вариант:

```bash
python picker.py -f names.txt
```

Несколько победителей без повторов:

```bash
python picker.py -f names.txt -n 3
```

Тесты:

```bash
python -m unittest test_picker
```

На Linux и macOS иногда нужно писать `python3` вместо `python`.

## Параметры

| Параметр | Что делает |
|---|---|
| `варианты` | строки через пробел |
| `-f`, `--file` | файл, пустые строки пропускаются |
| `-n`, `--count` | сколько выбрать, без повторов |

## Что нужно

Python 3.8 или новее. Проверить: `python --version`.

## Лицензия

MIT.
