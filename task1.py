import math


def find_three_squares(n: int):
    if n < 3:
        return None

    limit = math.isqrt(n)
    for x in range(1, limit + 1):
        x2 = x * x
        for y in range(1, limit + 1):
            rem = n - x2 - y * y
            if rem <= 0:
                continue
            z = math.isqrt(rem)
            if z >= 1 and z * z == rem:
                return x, y, z
    return None


def main():
    n = int(input("Введите натуральное число n: "))
    if n <= 0:
        print("Число должно быть натуральным (n >= 1).")
        return

    result = find_three_squares(n)
    if result is not None:
        x, y, z = result
        print(f"Да, можно: {n} = {x}^2 + {y}^2 + {z}^2")
    else:
        print(f"Число {n} нельзя представить в виде суммы трёх квадратов натуральных чисел.")


if __name__ == "__main__":
    main()