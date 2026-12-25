# Лабораторная работа № 10. Файлы и комплексные задачи

Вариант 3 — список покупок. Практика, комплексная задача и самостоятельные задания выполнены на Python. Групповое задание и самостоятельное задание 7 также выполнены на C++.

## Запуск

Python 3.10 и новее, только стандартная библиотека. Откройте терминал в папке lab10:

```powershell
python main.py
```

Можно запускать каждый скрипт отдельно. Для C++ (MinGW-w64 с поддержкой C++17):

```powershell
g++ -std=c++17 -Wall -Wextra -pedantic shopping.cpp -o shopping.exe
.\shopping.exe
```

Оба решения используют один файл data/purchases.txt (название;цена, десятичная точка, максимум два знака после неё; цена от 0 до 999999999.99 рублей). Дороже 1000 означает строго больше 1000. Некорректные строки пропускаются с предупреждением.

## Продвинутые самостоятельные задания

В меню `main.py` пункты 9, 10 и 11 соответствуют самостоятельным заданиям № 5–7. Также их можно запустить отдельно:

```powershell
python independent_5.py
python independent_6.py
python independent_7.py data/numbers.txt
g++ -std=c++17 -Wall -Wextra -pedantic independent_7.cpp -o safe_read.exe
.\safe_read.exe data/numbers.txt
```

## Состав проекта

- practice_1.py — вывод строк с ERROR.
- practice_2.py — сумма, среднее, максимум и минимум чисел.
- shopping.py и shopping.cpp — вариант 3.
- log_analysis.py — регулярное выражение для разбора логов, статистика, output/report.txt.
- independent_1.py — ввод и чтение output/notes.txt (добавление).
- independent_2.py — 10 случайных чисел в output/numbers.txt и статистика в output/result.txt (при обычном запуске числа новые).
- independent_3.py — средний балл каждого студента, модуль csv.
- independent_4.py — запись строк ERROR в output/errors.log.
- independent_5.py — статистика ERROR, WARNING и INFO, output/sr5/report.txt.
- independent_6.py — менеджер задач, output/tasks.txt.
- independent_7.py и independent_7.cpp — безопасное чтение файла.
- data/ — готовые входные файлы UTF-8.
- main.py — меню запуска Python-скриптов.

Папка `output` создаётся автоматически; сгенерированные файлы не нужно добавлять в коммиты. Отчёт и результаты можно получить повторным запуском программ; notes.txt дополняется, tasks.txt хранит сохранённые задачи, остальные выходные файлы перезаписываются. Для задания 5 отчёт расположен в отдельной папке output/sr5, чтобы не перезаписывать отчёт комплексной задачи.

## Обновление репозитория

После добавления заданий проверьте историю коммитов и отправьте изменения на GitHub:

```powershell
git status
git log --oneline
git push
```
