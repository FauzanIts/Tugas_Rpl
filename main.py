from calculator import add, average


def main() -> None:
    numbers = [2, 3, 5]
    total = add(numbers[0], numbers[1])
    avg = average(numbers)

    print("Contoh perhitungan TBP:")
    print(f"  {numbers[0]} + {numbers[1]} = {total}")
    print(f"  Rata-rata dari {numbers} = {avg:.2f}")


if __name__ == "__main__":
    main()
