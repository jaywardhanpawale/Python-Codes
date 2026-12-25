charac = input("Enter a character:")

def Vowels(charac):
    if charac in "aeiouAEIOU":
        print("Vowel")
    else:
        print("Consonant")

def main():
    Vowels(charac)

if __name__ == "__main__":
    main()