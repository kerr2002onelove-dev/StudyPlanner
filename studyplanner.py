# StudyPlanner - простая консольная программа для учёта учебных работ.
# Данные хранятся только пока программа запущена.

tasks = []  # список работ; каждая работа - словарь


def show_menu():
    print("")
    print("=== StudyPlanner ===")
    print("1. Добавить работу")
    print("2. Показать все работы")
    print("3. Отметить работу выполненной")
    print("0. Выход")


def add_task():
    title = input("Название работы: ")
    subject = input("Дисциплина: ")
    deadline = input("Срок сдачи (дд.мм.гггг): ")

    if title == "":
        print("Ошибка: название не может быть пустым.")
        return

    task = {
        "title": title,
        "subject": subject,
        "deadline": deadline,
        "done": False,
    }
    tasks.append(task)
    print("Работа добавлена.")


def show_tasks():
    if len(tasks) == 0:
        print("Список работ пуст.")
        return

    number = 1
    for task in tasks:
        if task["done"]:
            status = "выполнено"
        else:
            status = "не выполнено"
        print(str(number) + ". " + task["title"] + " (" + task["subject"] + "), срок: " + task["deadline"] + " - " + status)
        number = number + 1


def mark_done():
    show_tasks()
    if len(tasks) == 0:
        return

    text = input("Номер выполненной работы: ")
    if not text.isdigit():
        print("Ошибка: нужно ввести число.")
        return

    number = int(text)
    if number < 1 or number > len(tasks):
        print("Ошибка: работы с таким номером нет.")
        return

    tasks[number - 1]["done"] = True
    print("Работа отмечена выполненной.")


def main():
    while True:
        show_menu()
        choice = input("Выберите пункт меню: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            mark_done()
        elif choice == "0":
            print("До свидания!")
            break
        else:
            print("Ошибка: такого пункта меню нет.")


main()
