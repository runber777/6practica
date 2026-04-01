import os
from config import ROOT_DIR


def main() -> None:
    print("Выберите операцию:")
    print("==Работа с директориями==")
    print("1. Создание директории")
    print("2. Удаление директории")
    print("3. Просмотр директории")
    print("==Работа с файлами==")
    print("4. Создание файла")
    print("5. Чтение файла")
    print("6. Удаление файла")
    print("7. Копирование файла")
    print("8. Перемещение файла")
    print("9. Переименовывание файла")

    choice = input("\nВыбор (1-9): ").strip()

    if choice == "1":
        directory_create()
    elif choice == "2":
        directory_delete()
    elif choice == "3":
        directory_check()
    elif choice == "4":
        file_create()
    elif choice == "5":
        file_read()
    elif choice == "6":
        file_delete()
    elif choice == "7":
        file_copy()
    elif choice == "8":
        file_move()
    elif choice == "9":
        file_rename()

    else:
        print("Такого варианта нет")
        main()

def is_safe_path(user_path):
    # 1. Собираем полный путь
    full_path = os.path.join(ROOT_DIR, user_path)

    # 2. Убираем ../ и делаем абсолютный
    full_path = os.path.abspath(full_path)

    # 3. Проверка: путь внутри ROOT_DIR?
    if os.path.commonpath([ROOT_DIR, full_path]) == ROOT_DIR:
        return full_path
    else:
        return None


def directory_create():
    path = input("Введите путь: ")
    safe = is_safe_path(path)

    if not safe:
        print("Нельзя выходить за пределы рабочей папки")

    if os.path.exists(safe):
        print("Уже существует")
    else:
        os.makedirs(safe)
        print("Директория создана")
    main()


def directory_delete():
    path = input("Введите путь: ")
    safe = is_safe_path(path)

    if not safe:
        print("Нельзя выходить за пределы рабочей папки")

    if not os.path.exists(safe):
        print("Не существует")
    try:
        os.rmdir(safe)
    except OSError:
        print("Папка не пустая")
    main()


def directory_check():
    path = input("Введите путь: ")
    safe = is_safe_path(path)

    if not safe:
        print("Нельзя выходить за пределы рабочей папки")

    for root, dirs, files in os.walk(safe):
        for file in files:
            print(os.path.join(root, file))
    main()


def file_create():
    path = input("Введите путь: ")
    safe = is_safe_path(path)

    if not safe:
        print("Нельзя выходить за пределы рабочей папки")

    try:
        with open(safe, "w") as f:
            pass
        print("Файл создан")

    except Exception as e:
        print("Ошибка:", e)
    main()


def file_read():
    path = input("Введите путь: ")
    safe = is_safe_path(path)

    if not safe:
        print("Нельзя выходить за пределы рабочей папки")

    try:
        with open(safe, "r", encoding="utf-8") as f:
            content = f.read()
        print(content)

    except Exception as e:
        print("Ошибка", e)
    main()

def file_delete():
    path = input("Введите путь: ")
    safe = is_safe_path(path)

    if not safe:
        print("Нельзя выходить за пределы рабочей папки")

    try:
        os.remove(safe)

    except Exception as e:
        print("Ошибка:", e)
    main()

def file_copy():
    path = input("Введите путь откуда копировать: ")
    safe = is_safe_path(path)

    if not safe:
        print("Нельзя выходить за пределы рабочей папки")

    path2 = input("Введите путь куда копировать: ")
    safe2 = is_safe_path(path2)

    if not safe2:
        print("Нельзя выходить за пределы рабочей папки")

    try:
        os.system(f'copy "{safe}" "{safe2}"')
    except Exception as e:
        print("Ошибка: ", e)
    main()

def file_move():
    path = input("Введите путь откуда переносить: ")
    safe = is_safe_path(path)

    if not safe:
        print("Нельзя выходить за пределы рабочей папки")

    path2 = input("Введите путь куда переносить: ")
    safe2 = is_safe_path(path2)

    if not safe2:
        print("Нельзя выходить за пределы рабочей папки")

    try:
        if os.path.isdir(safe2):
            filename = os.path.basename(safe)
            safe2 = os.path.join(safe2, filename)

        os.rename(safe, safe2)
        print("Перемещено")

    except Exception as e:
        print("Ошибка:", e)
    main()

def file_rename():
    path = input("Введите путь к файлу для переименования: ")
    safe = is_safe_path(path)

    if not safe:
        print("Нельзя выходить за пределы рабочей папки")

    if not os.path.isfile(safe):
        print("Файл не существует или это не файл")


    new_name = input("Введите новое имя файла: ").strip()
    if not new_name:
        print("Имя не может быть пустым")

    dir_path = os.path.dirname(safe)
    safe_new = os.path.join(dir_path, new_name)

    if os.path.exists(safe_new):
        print("Файл с таким именем уже существует")


    try:
        os.rename(safe, safe_new)
        print(f"Файл переименован: {safe_old} → {safe_new}")
    except Exception as e:
        print("Ошибка:", e)
    main()
main()
