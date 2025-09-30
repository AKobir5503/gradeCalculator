def get_letter_grade(percent):
    """Convert numeric grade to letter grade."""
    if percent >= 90:
        return "A"
    elif percent >= 80:
        return "B"
    elif percent >= 70:
        return "C"
    elif percent >= 60:
        return "D"
    else:
        return "F"


def main():
    print("=== Grade Calculator ===")
    num_sections = int(input("How many grade sections? "))

    total_weight = 0
    final_grade = 0

    for i in range(num_sections):
        print(f"\nSection {i+1}:")
        name = input("  Section name: ")
        weight = float(input("  Section weight (%): "))
        grade = float(input("  Section grade (%): "))

        contribution = (weight / 100) * grade
        final_grade += contribution
        total_weight += weight

        print(f"  -> {name} contributes {contribution:.2f}% to final grade")

    print("\n--------------------------------")
    if total_weight != 100:
        print(f"⚠️ Warning: total weight = {total_weight}%. It should equal 100%.")
    
    print(f"Final Grade: {final_grade:.2f}%")
    print(f"Letter Grade: {get_letter_grade(final_grade)}")


if __name__ == "__main__":
    main()
