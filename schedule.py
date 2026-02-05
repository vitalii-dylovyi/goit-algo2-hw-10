# Визначення класу Teacher
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = set()  # предмети, призначені при складанні розкладу

    def __repr__(self):
        return f"Teacher({self.first_name} {self.last_name})"


def create_schedule(subjects, teachers):
    """
    Жадібний алгоритм покриття множини: на кожному кроці обираємо викладача,
    який покриває найбільше ще непокритих предметів; при однаковій кількості — наймолодшого.
    """
    uncovered = set(subjects)
    schedule = []

    while uncovered:
        best_teacher = None
        best_new_cover = set()

        for teacher in teachers:
            if teacher in schedule:
                continue
            # Скільки непокритих предметів цей викладач може покрити
            new_cover = teacher.can_teach_subjects & uncovered
            if len(new_cover) > len(best_new_cover):
                best_new_cover = new_cover
                best_teacher = teacher
            elif len(new_cover) == len(best_new_cover) and new_cover and best_teacher is not None:
                # однакова кількість — обираємо наймолодшого
                if teacher.age < best_teacher.age:
                    best_new_cover = new_cover
                    best_teacher = teacher

        if best_teacher is None or not best_new_cover:
            # не вдалося нікого призначити на непокриті предмети
            return None

        best_teacher.assigned_subjects = best_new_cover
        schedule.append(best_teacher)
        uncovered -= best_new_cover

    return schedule


if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    # Створення списку викладачів
    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'}),
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
