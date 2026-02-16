class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(grade, int) and 1 <= grade <= 10:
            if course in self.courses_attached and course in student.courses_in_progress:
                if course in student.grades:
                    student.grades[course] += [grade]
                else:
                    student.grades[course] = [grade]

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_rating(self):
        if self.grades:
            all_grades = []
            for course_grades in self.grades.values():
                all_grades.extend(course_grades)
            return sum(all_grades) / len(all_grades)
        return 0

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {self.average_rating()}"

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_rating() < other.average_rating()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.average_rating() <= other.average_rating()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_rating() > other.average_rating()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.average_rating() >= other.average_rating()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.average_rating() == other.average_rating()
        return NotImplemented


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and isinstance(grade, int) and 1 <= grade <= 10:
            if course in self.courses_in_progress and course in lecturer.courses_attached:
                if course in lecturer.grades:
                    lecturer.grades[course] += [grade]
                else:
                    lecturer.grades[course] = [grade]
                    return None

    def average_rating(self):
        if self.grades:
            all_grades = []
            for course_grades in self.grades.values():
                all_grades.extend(course_grades)
            return sum(all_grades) / len(all_grades)
        return 0

    def __str__(self):
        courses_in_progress_str = ', '.join(self.courses_in_progress)
        finished_courses_str = ', '.join(self.finished_courses)
        return (f"Имя: {self.name}\nФамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {self.average_rating()}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}")

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.average_rating() < other.average_rating()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Student):
            return self.average_rating() <= other.average_rating()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.average_rating() > other.average_rating()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.average_rating() >= other.average_rating()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.average_rating() == other.average_rating()
        return NotImplemented