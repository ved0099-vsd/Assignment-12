def Factors(no):
    for i in range(1, no + 1):
        if no % i == 0:
            print(i, end=" ")

def main():
    Factors(12)

if __name__ == "__main__":
    main()