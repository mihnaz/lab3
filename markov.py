def markov(s, rules):
    while True:
        for pattern, replacement in rules:
            if pattern in s:
                stop = replacement.startswith(".")
                if stop:
                    replacement = replacement[1:]
                s = s.replace(pattern, replacement, 1)
                if stop:
                    return s
                break
        else:
            return s



BINARY_TO_UNARY = [
    ("|D", "D||"),  # удвоить очередную палочку
    ("D", ""),      # убрать служебный маркер
    ("1#", "|#"),   # прибавить единицу
    ("#0", "D#"),   # бит 0: удвоить результат
    ("#1", "D1#"),  # бит 1: удвоить и запомнить +1
    ("#", ""),      # убрать границу в конце
]


def binary_to_unary(bits):
    return markov("#" + bits, BINARY_TO_UNARY)


if __name__ == "__main__":
    for bits in ("0", "1", "1011", "100101"):
        tallies = binary_to_unary(bits)
        print(f"{bits:>8} -> {tallies or '∅'}  ({len(tallies)})")
