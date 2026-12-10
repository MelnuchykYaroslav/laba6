from laba6 import make_positive

@make_positive
def subtract_numbers(a, b):
    return a - b



if __name__ == "__main__":
    num1 = 10
    num2 = 25

    answer = subtract_numbers(num1, num2)
    print(f"Різниця чисел {num1} та {num2} за модулем: {answer}")
