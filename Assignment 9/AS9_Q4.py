def cube(no):
    return no*no*no

def main():
    value = int(input("Enter Number:"))

    ans = cube(value)
    print("Cube of", value, "is", ans)


if __name__ == "__main__":
    main()
