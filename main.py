from notas_musicais.escalas import sum_vector


def is_even(n):
    return n % 2 == 0


def main():
    print("Hello from notas-musicais!")
    vector = [1, 2, 3, 4]
    print(f"Soma {vector} é {sum_vector(vector)}")


# if __name__ == "__main__":
#     main()
