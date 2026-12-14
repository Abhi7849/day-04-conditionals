"""
Day 04 - Conditionals in Python
A small grade checker tool: enter marks (0-100) and get grade + result.
Run:  python main.py        (asks for marks)
      python main.py 85     (checks 85 directly)
"""
import sys


def get_grade(marks):
    """Return (grade, remark) using if / elif / else."""
    if marks >= 90:
        return "A+", "Excellent work!"
    elif marks >= 80:
        return "A", "Very good!"
    elif marks >= 70:
        return "B", "Good job!"
    elif marks >= 60:
        return "C", "Fair - keep improving."
    elif marks >= 50:
        return "D", "Passed, but work harder."
    elif marks >= 40:
        return "E", "Just passed. Revise the basics."
    else:
        return "F", "Not passed yet. Practice and try again."


def main():
    # Take marks from the command line, or ask the user
    if len(sys.argv) > 1:
        text = sys.argv[1]
    else:
        text = input("Enter your marks (0-100): ").strip()

    # Friendly error handling for wrong input
    try:
        marks = float(text)
    except ValueError:
        print("Please enter a number, for example: 85")
        return

    if marks < 0 or marks > 100:
        print("Marks must be between 0 and 100.")
        return

    grade, remark = get_grade(marks)
    result = "PASS ✅" if marks >= 40 else "FAIL ❌"

    print(f"Marks  : {marks:g}/100")
    print(f"Grade  : {grade}")
    print(f"Result : {result}")
    print(f"Remark : {remark}")


if __name__ == "__main__":
    main()
