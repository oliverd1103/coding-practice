# creates two lists of student points and student exercises based on user input
def student_stats():
    points = []
    exercises = []
    while True:
        user_input = (input("Please type in exam points and exercises completed: "))
        if user_input == "":
            break
        parts = user_input.split()

        student_points = int(parts[0])
        student_exercises = int(parts[1])

        points.append(student_points)
        exercises.append(student_exercises)
    return points, exercises

# determines the grade of each student and returns a list of grades 0 - 5
def grades(points, exercises):
    final_grades = []
    for i in range(len(points)):
        total_points = points[i] + (exercises[i] // 10)
        if points[i] < 10:        # Automatic fail cutoff rule
            grade = 0
        elif total_points >= 28:
            grade = 5
        elif total_points >= 24:
            grade = 4
        elif total_points >= 21:
            grade = 3
        elif total_points >= 18:
            grade = 2
        elif total_points >= 15:
            grade = 1
        else:
            grade = 0
        final_grades.append(grade)
    return final_grades

# averages the points of each student
def points_average(points, exercises):
    total = 0
    for i in range(len(points)):
        total += points[i] + (exercises[i] // 10)
    average = total / len(points)
    return average

# calculates the number of students with passing grades and returns a percentage
def pass_percentage(grades):
    passing_grade = 0
    for i in grades:
        if i > 0:
            passing_grade += 1
    pass_percent = (passing_grade / len(grades)) * 100
    return pass_percent

# formats a diagram disaplaying a determined number of stars next to grade numbers 0 - 5
def grade_distribution(grades):
    i = 5
    while i >= 0:
        stars = "*" * grades.count(i)
        print(f"{i:3}: {stars}")
        i -= 1
        


def main():
    exam_points, completed_exercises = student_stats()
    final_grades = grades(exam_points, completed_exercises)
    average = points_average(exam_points, completed_exercises)
    pass_percent = pass_percentage(final_grades)
    print("Statistics:")
    print(f"Points average: {average:.1f}")
    print (f"Pass percentage: {pass_percent:.1f}")
    print("Grade distribution: ")
    grade_distribution(final_grades)



main()
