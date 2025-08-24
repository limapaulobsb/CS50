def main():
    str = input("Enter a message: ")
    print(convert(str))


def convert(str):
    return str.replace(":)", "🙂").replace(":(", "🙁")


main()
