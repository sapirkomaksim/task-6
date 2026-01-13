import os
import csv

FILE = "poll.csv"

def load_data():
    data = []
    if not os.path.exists(FILE):
        return []

    with open(FILE, 'r', encoding='utf-8') as f:
        reader = csv.reader(f, delimiter=';')
        for row in reader:
            if len(row) == 3:
                data.append([row[0], row[1], int(row[2])])
    return data

def save_data(data):
    with open(FILE, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, delimiter=';')
        writer.writerows(data)

def get_unique_questions(data):
    questions = []
    seen = set()
    for row in data:
        if row[0] not in seen:
            questions.append(row[0])
            seen.add(row[0])
    return questions


def create_poll(data):
    print("\nСтворення опитування")
    question = input("Введіть текст питання: ").strip()
    if not question:
        print("Питання не може бути порожнім!")
        return data

    options = []
    print("Введіть варіанти відповідей (натисніть Enter без тексту, щоб завершити):")
    while True:
        option = input(f"Варіант {len(options) + 1}: ").strip()
        if not option:
            if len(options) < 2:
                print("Потрібно мінімум 2 варіанти!")
                continue
            break
        options.append(option)
    for opt in options:
        data.append([question, opt, 0])
    
    save_data(data) 
    print("Опитування створено успішно!")
    return data

def vote_poll(data):
    questions = get_unique_questions(data)
    
    if not questions:
        print("Немає активних опитувань для голосування.")
        return data

    print("\nОпитування")
    for i, q in enumerate(questions, 1):
        print(f"{i}. {q}")
    
    try:
        q_idx = int(input("Оберіть номер питання: ")) - 1
        if q_idx < 0 or q_idx >= len(questions):
            print("Невірний номер.")
            return data
    except ValueError:
        print("Введіть число!")
        return data

    selected_q = questions[q_idx]
    
    relevant_options = []
    for index, row in enumerate(data):
        if row[0] == selected_q:
            relevant_options.append((index, row[1])) 

    print(f"\nПитання: {selected_q}")
    for i, (idx, name) in enumerate(relevant_options, 1):
        print(f"{i}. {name}")

    try:
        opt_idx = int(input("Ваш вибір: ")) - 1
        if opt_idx < 0 or opt_idx >= len(relevant_options):
            print("Невірний номер варіанту.")
            return data
    except ValueError:
        print("Введіть число!")
        return data

    original_index = relevant_options[opt_idx][0]
    data[original_index][2] += 1 
    
    save_data(data)
    print("Ваш голос зараховано!")
    
    show_results_for_question(data, selected_q)
    return data

def show_results_for_question(data, question):
    print(f"\nРезультати для: {question}")
    
    candidates = []
    for row in data:
        if row[0] == question:
            candidates.append((row[1], row[2]))
            print(f"{row[1]} — {row[2]} голос(ів)")
    
    if candidates:
        max_votes = max(votes for name, votes in candidates)
        leaders = [name for name, votes in candidates if votes == max_votes]
        print(f"Лідер: {', '.join(leaders)}")

def show_results_menu(data):
    questions = get_unique_questions(data)
    
    if not questions:
        print("Немає опитувань для перегляду.")
        return

    print("\nРезультати опитувань:")
    for i, q in enumerate(questions, 1):
        print(f"{i}. {q}")
        
    try:
        q_idx = int(input("Оберіть номер питання: ")) - 1
        if q_idx < 0 or q_idx >= len(questions):
            print("Невірний номер.")
            return
        
        show_results_for_question(data, questions[q_idx])

    except ValueError:
        print("Введіть число")

def main():
    data = load_data()
    
    while True:
        print("\nМеню:")
        print("1. Створити нове опитування")
        print("2. Проголосувати")
        print("3. Показати результати")
        print("4. Вихід")
        
        choice = input("Ваша дія: ")
        
        if choice == '1':
            data = create_poll(data)
        elif choice == '2':
            data = vote_poll(data)
        elif choice == '3':
            show_results_menu(data)
        elif choice == '4':
            print("Програма закінчила роботу")
            break
        else:
            print("Введіть номер від 1 до 4")

if __name__ == "__main__":
    main()