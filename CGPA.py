def score_to_grade_point(score):
    """Convert score (0-100) to grade and grade point"""
    if 70 <= score <= 100:
        return "A", 5
    elif 60 <= score <= 69:
        return "B", 4
    elif 50 <= score <= 59:
        return "C", 3
    elif 45 <= score <= 49:
        return "D", 2
    elif 40 <= score <= 44:
        return "E", 1
    else:
        return "F", 0

def get_valid_number(prompt, min_val, max_val):
    """Ask again if user enters invalid number - so program no crash"""
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Error! Enter a number between {min_val} and {max_val}. Try again.")
        except ValueError:
            print("Error! Please enter a number only.")

def get_class_of_degree(gpa):
    """Nigerian university grading system"""
    if gpa >= 4.50:
        return "First Class"
    elif gpa >= 3.50:
        return "Second Class Upper (2:1)"
    elif gpa >= 2.40:
        return "Second Class Lower (2:2)"
    elif gpa >= 1.50:
        return "Third Class"
    elif gpa >= 1.00:
        return "Pass"
    else:
        return "Fail"

def main():
    print("=== CGPA CALCULATOR ===")
    name = input("Enter your name: ")
    dept = input("Enter your department: ")
    
    num_courses = get_valid_number("How many courses are you offering? ", 1, 20)

    total_units = 0
    total_points = 0
    results = []

    for i in range(1, num_courses + 1):
        print(f"\n--- Course {i} ---")
        code = input("Course code (e.g CSC 101): ").upper()
        unit = get_valid_number("Credit unit (e.g 3): ", 1, 6)
        score = get_valid_number("Score (0-100): ", 0, 100)

        grade, gp = score_to_grade_point(score)
        weighted = unit * gp

        total_units += unit
        total_points += weighted
        results.append((code, unit, score, grade, gp, weighted))

    gpa = total_points / total_units if total_units > 0 else 0
    degree_class = get_class_of_degree(gpa)

    # Display result
    print("\n========== RESULT ==========")
    print(f"Name: {name}")
    print(f"Department: {dept}")
    print(f"{'Code':<10} {'Unit':<6} {'Score':<6} {'Grade':<6} {'GP':<4} {'Weighted'}")
    for code, unit, score, grade, gp, weighted in results:
        print(f"{code:<10} {unit:<6} {score:<6} {grade:<6} {gp:<4} {weighted}")
    
    print(f"\nTotal Credit Units: {total_units}")
    print(f"Total Grade Points: {total_points}")
    print(f"GPA: {gpa:.2f}")
    print(f"Class of Degree: {degree_class}")

    # Save to file
    with open("result.txt", "w") as f:
        f.write(f"Name: {name}\nDepartment: {dept}\n")
        f.write(f"Total Credit Units: {total_units}\n")
        f.write(f"Total Grade Points: {total_points}\n")
        f.write(f"GPA: {gpa:.2f}\n")
        f.write(f"Class of Degree: {degree_class}\n")
    print("\nResult saved to result.txt")

if __name__ == "__main__":
    main()