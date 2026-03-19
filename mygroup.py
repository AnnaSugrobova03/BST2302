groupmates = [
    {
        "name": "Альбина",
        "surname": "Джабраилова",
        "exams": ["БД", "АИС", "КТ"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Дарья",
        "surname": "Харисова",
        "exams": ["Сети", "АИС", "ПСУБД"],
        "marks": [2, 2, 2]
    },
    {
        "name": "Евгения",
        "surname": "Яковлева",
        "exams": ["АИС", "БД", "МСС"],
        "marks": [5, 5, 4]
    },
    {
        "name": "Анна",
        "surname": "Зайцева",
        "exams": ["ОИБ", "1С", "КТ"],
        "marks": [4, 5, 4]
    },
    {
        "name": "Анна",
        "surname": "Сугробова",
        "exams": ["СТ", "1С", "АИС"],
        "marks": [3, 4, 5]
    }
]

# Функция для вычисления среднего балла студента
def get_average_mark(student):
    marks = student["marks"]
    return sum(marks) / len(marks)

# Функция для вывода всех студентов
def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(15), u"Экзамены".ljust(30), u"Оценки".ljust(20), u"Ср.балл".ljust(10))
    print("-" * 90)
    
    for student in students:
        avg_mark = get_average_mark(student)
        print(
            student["name"].ljust(15), 
            student["surname"].ljust(15), 
            str(student["exams"]).ljust(30), 
            str(student["marks"]).ljust(20),
            str(round(avg_mark, 2)).ljust(10)
        )

# Функция фильтрации студентов по среднему баллу
def filter_students_by_average(students, min_average):
    filtered_students = []
    
    for student in students:
        avg_mark = get_average_mark(student)
        if avg_mark >= min_average:
            filtered_students.append(student)
    
    return filtered_students

# Основная программа
if __name__ == "__main__":
    print("=" * 90)
    print("СПИСОК ВСЕХ СТУДЕНТОВ")
    print("=" * 90)
    print_students(groupmates)
    
    print("\n" + "=" * 90)
    # Ввод порога для фильтрации
    try:
        min_avg = float(input("Введите минимальный средний балл для фильтрации: "))
        
        filtered = filter_students_by_average(groupmates, min_avg)
        
        print("\n" + "=" * 90)
        print(f"СТУДЕНТЫ СО СРЕДНИМ БАЛЛОМ НЕ МЕНЕЕ {min_avg}")
        print("=" * 90)
        
        if filtered:
            print_students(filtered)
        else:
            print(f"Нет студентов со средним баллом {min_avg} или выше")
            
    except ValueError:
        print("Ошибка: введите корректное число")