class StudentDatabase:
    student_list = []
    @classmethod
    def add_student(cls, student_obj):
        cls.student_list.append(student_obj)
    @classmethod
    def find_student_by_id(cls, student_id):
        for student in cls.student_list:
            if student.get_student_id() == student_id:
                return student
        return None
class Student:
    def __init__(self, student_id, name, department, is_enrolled=False):
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.__is_enrolled = is_enrolled
        StudentDatabase.add_student(self)
    def get_student_id(self):
        return self.__student_id
    def enroll_student(self):
        if self.__is_enrolled:
            print(f"\n[Error] Student '{self.__name}' (ID: {self.__student_id}) is already enrolled!")
        else:
            self.__is_enrolled = True
            print(f"\n[Success] Student '{self.__name}' (ID: {self.__student_id}) has been enrolled successfully.")
    def drop_student(self):
        if not self.__is_enrolled:
            print(f"\n[Error] Student '{self.__name}' (ID: {self.__student_id}) is not currently enrolled!")
        else:
            self.__is_enrolled = False
            print(f"\n[Success] Student '{self.__name}' (ID: {self.__student_id}) has been dropped.")

    def view_student_info(self):
        status = "Enrolled" if self.__is_enrolled else "Not Enrolled"
        print(f"ID: {self.__student_id} | Name: {self.__name} | Department: {self.__department} | Status: {status}")


s1 = Student(101, "Miraz Mohammad", "CSE", True)
s2 = Student(102, "Sakib Al Hasan", "EEE", False)
s3 = Student(103, "Tamim Iqbal", "BBA", True)
s4 = Student(104, "Mushfiqur Rahim", "CSE", False)


def main():
    while True:
        print("\n" + "-" * 35)
        print("   STUDENT MANAGEMENT SYSTEM")
        print("-" * 35)
        print("1. View All Students")
        print("2. Enroll Student")
        print("3. Drop Student")
        print("4. Exit")
        print("-" * 35)

        choice = input("Enter your choice (1-4): ").strip()
        def is_enrolled(self):
            return self.__is_enrolled
            
        if choice == '1':
            print("\n--- All Students Information ---")
            if not StudentDatabase.student_list:
                print("No students found in the database.")
            else:
                for student in StudentDatabase.student_list:
                    student.view_student_info()

        elif choice == '2':
            try:
                std_id = int(input("\nEnter Student ID to enroll: "))
                student = StudentDatabase.find_student_by_id(std_id)
                if student:
                    student.enroll_student()
                else:
                    print(f"\n[Error] Invalid Student ID: {std_id}. Student not found!")
            except ValueError:
                print("\n[Error] Please enter a valid numeric Student ID!")

        elif choice == '3':
            try:
                std_id = int(input("\nEnter Student ID to drop: "))
                student = StudentDatabase.find_student_by_id(std_id)
                if student:
                    student.drop_student()
                else:
                    print(f"\n[Error] Invalid Student ID: {std_id}. Student not found!")
            except ValueError:
                print("\n[Error] Please enter a valid numeric Student ID!")

        elif choice == '4':
            print("\nExiting the system. Goodbye:)")
            break

        else:
            print("\n[Error] Invalid choice! Please select a number between 1 and 4.")


if __name__ == "__main__":
    main()