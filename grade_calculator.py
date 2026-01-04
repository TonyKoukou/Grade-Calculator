# ------------------------------------------------------
# Copyright (c) 2026 Antonis Koukoumelas. All rights reserved.
# Αυτό το project δημιουργήθηκε από Antonis Koukoumelas.
# ------------------------------------------------------

# grade_calculator.py

# Αρχείο με βαθμούς (grades.txt)
# Format: Name,Grade1,Grade2,Grade3
# Παράδειγμα:
# Maria,18,19,20
# John,15,17,16

def read_grades(filename):
    students = {}
    try:
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                name = parts[0]
                grades = list(map(float, parts[1:]))
                students[name] = grades
    except FileNotFoundError:
        print(f"{filename} δεν βρέθηκε. Δημιουργήστε το αρχείο με βαθμούς.")
    return students

def calculate_average(students):
    averages = {}
    for name, grades in students.items():
        avg = sum(grades)/len(grades)
        averages[name] = avg
    return averages

def save_report(averages, filename="report.txt"):
    with open(filename, "w") as f:
        for name, avg in averages.items():
            f.write(f"{name}: {avg:.2f}\n")
    print(f"Η αναφορά αποθηκεύτηκε στο {filename}")

def main():
    students = read_grades("grades.txt")
    if students:
        averages = calculate_average(students)
        for name, avg in averages.items():
            print(f"{name}: {avg:.2f}")
        save_report(averages)

if __name__ == "__main__":
    main()
