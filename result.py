def calculate_grade(marks):
    if marks >= 75:
        return "Distinction"
    elif marks >= 60:
        return "First Class"
    elif marks >= 40:
        return "Pass"
    else:
        return "Fail"

if __name__ == "__main__":
    marks = int(input("Enter marks: "))
    print("Result:", calculate_grade(marks))