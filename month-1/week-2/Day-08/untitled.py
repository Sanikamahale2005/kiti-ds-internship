def calculate_grade(marks):
    if marks >= 85:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"


def is_even(num):
    return num % 2 == 0


def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def clean_text(text):
    return text.strip().title()


def calculate_percentage(obtained, total):
    if total == 0:
        return 0
    return round((obtained / total) * 100, 2)


if __name__ == "__main__":
    print("Grade for 88:", calculate_grade(88))
    print("Is 12 even?:", is_even(12))
    print("30 C in Fahrenheit:", celsius_to_fahrenheit(30))
    print("Cleaned text:", clean_text("   sanika mahale  "))
    print("Percentage (420/500):", calculate_percentage(420, 500))
