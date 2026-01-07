def get_student_details():
    x = "nandan"   # name
    y = 85         # marks
    z = 21         # age

    return {
        "name": x,
        "marks": y,
        "age": z
    }

def main():
    details = get_student_details()
    print(details)

if __name__ == "__main__":
    main()
