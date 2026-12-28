#write a lambda function using a filter() which accepts a list of Strings and returns a list of strings having length greater than 5.

Length = lambda Str: len(Str) > 5

def main():
    Data = input("Enter strings: ").split()

    FData = list(filter(Length, Data))

    print("Strings having length greater than 5 are:", FData)
    print("Count of strings are:", len(FData))

if __name__ == "__main__":
    main()