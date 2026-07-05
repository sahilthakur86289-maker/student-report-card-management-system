import json
import os


DATA_FILE = os.path.join("data", "students.json")


class Person:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no


class Student(Person):
    def __init__(self, name, roll_no, marks):
        super().__init__(name, roll_no)
        self.marks = marks

    def total_marks(self):
        return sum(self.marks.values())

    def percentage(self):
        return self.total_marks() / len(self.marks)

    def grade(self):
        percent = self.percentage()

        if percent >= 90:
            return "A+"
        if percent >= 80:
            return "A"
        if percent >= 70:
            return "B"
        if percent >= 60:
            return "C"
        if percent >= 50:
            return "D"
        return "Fail"

    def to_dict(self):
        return {
            "name": self.name,
            "roll_no": self.roll_no,
            "marks": self.marks,
        }


class ReportCardSystem:
    def __init__(self):
        self.students = []
        self.load_records()

    def add_student(self):
        print("\nAdd Student Record")
        name = input("Enter student name: ").strip()
        roll_no = input("Enter roll number: ").strip()

        if not name or not roll_no:
            print("Name and roll number cannot be empty.")
            return

        if self.find_student(roll_no) is not None:
            print("A student with this roll number already exists.")
            return

        subjects = ["English", "Maths", "Science", "Computer", "Social Science"]
        marks = {}

        for subject in subjects:
            marks[subject] = self.read_marks(subject)

        self.students.append(Student(name, roll_no, marks))
        self.save_records()
        print("Student record added successfully.")

    def display_records(self):
        print("\nStudent Report Cards")

        if not self.students:
            print("No records available.")
            return

        for student in self.students:
            self.print_report_card(student)

    def search_student(self):
        print("\nSearch Student")
        roll_no = input("Enter roll number to search: ").strip()
        student = self.find_student(roll_no)

        if student is None:
            print("Student record not found.")
        else:
            self.print_report_card(student)

    def delete_student(self):
        print("\nDelete Student Record")
        roll_no = input("Enter roll number to delete: ").strip()
        student = self.find_student(roll_no)

        if student is None:
            print("Student record not found.")
            return

        self.students.remove(student)
        self.save_records()
        print("Student record deleted successfully.")

    def find_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                return student
        return None

    def read_marks(self, subject):
        while True:
            try:
                marks = float(input(f"Enter marks for {subject}: "))

                if 0 <= marks <= 100:
                    return marks

                print("Marks should be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    def print_report_card(self, student):
        print("-" * 46)
        print(f"Name       : {student.name}")
        print(f"Roll No.   : {student.roll_no}")
        print("Marks")

        for subject, marks in student.marks.items():
            print(f"  {subject:<16}: {marks:>5.1f}")

        print(f"Total      : {student.total_marks():.1f}")
        print(f"Percentage : {student.percentage():.2f}%")
        print(f"Grade      : {student.grade()}")

    def save_records(self):
        os.makedirs("data", exist_ok=True)

        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump([student.to_dict() for student in self.students], file, indent=4)

    def load_records(self):
        if not os.path.exists(DATA_FILE):
            return

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                records = json.load(file)

            for record in records:
                self.students.append(
                    Student(record["name"], record["roll_no"], record["marks"])
                )
        except (json.JSONDecodeError, KeyError):
            print("Saved records could not be loaded.")


def show_menu():
    print("\nStudent Report Card Management System")
    print("1. Add Student")
    print("2. Display All Records")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")


def main():
    system = ReportCardSystem()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            system.add_student()
        elif choice == "2":
            system.display_records()
        elif choice == "3":
            system.search_student()
        elif choice == "4":
            system.delete_student()
        elif choice == "5":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
