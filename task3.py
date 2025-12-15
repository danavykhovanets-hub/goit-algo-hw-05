import timeit

# ===================== KMP =====================
def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(main_string, pattern):
    M = len(pattern)
    N = len(main_string)

    lps = compute_lps(pattern)
    i = j = 0

    while i < N:
        if pattern[j] == main_string[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

        if j == M:
            return i - j
    return -1


# ===================== №2 Boyer–Moore (підручник) =====================
def build_shift_table(pattern):
    table = {}
    length = len(pattern)
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    table.setdefault(pattern[-1], length)
    return table

def boyer_moore_search(text, pattern):
    shift_table = build_shift_table(pattern)
    i = 0

    while i <= len(text) - len(pattern):
        j = len(pattern) - 1
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
        if j < 0:
            return i
        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))
    return -1


# ===================== №3 Rabin–Karp (підручник) =====================
def polynomial_hash(s, base=256, modulus=101):
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value

def rabin_karp_search(main_string, substring):
    substring_length = len(substring)
    main_string_length = len(main_string)

    base = 256
    modulus = 101

    substring_hash = polynomial_hash(substring, base, modulus)
    current_slice_hash = polynomial_hash(main_string[:substring_length], base, modulus)

    h_multiplier = pow(base, substring_length - 1) % modulus

    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if main_string[i:i+substring_length] == substring:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (current_slice_hash - ord(main_string[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(main_string[i + substring_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1


# ===================== КІНЦІВКА: МАКСИМАЛЬНО ПРОСТО =====================

text1 = """.Пошук – поширена дія, яка виконується в бізнес-додатках. Розглянемо деякі реалізації відомих алгоритмів пошуку [2] на Java.
Лінійний або послідовний пошук – найпростіший алгоритм пошуку. Він рідко використовується через свою неефективність. По суті, це метод повного перебору, і він поступається іншим алгоритмам [3]. У лінійного пошуку немає передумов до стану структури даних. Алгоритм шукає елемент у заданій структурі даних, поки не досягне кінця структури. При знаходженні елемента повертається його позиція у структурі даних. Якщо елемент не знайдений, повертаємо -1. Лінійний пошук можна використовувати для малого, несортоване набору даних, який не збільшується в розмірах.."""
text2 = """Метою даної роботи є дослідження та програмна реалізація методів і структур даних для побудови бази даних рекомендаційної системи, щоб порівняти ефективність їх використання за затратами часу та пам’яті. Наявність великої кількості різних методів реалізації баз даних викликає необхідність порівняльного аналізу та вибору оптимального методу і структури даних для зберігання інформації у рекомендаційних системах."""

Підрядки: реальний + вигаданий
real_sub = "алгоритм"
fake_sub = "квантовий пошук"

# 3) Скільки разів міряємо (timeit)
N = 20

print("ARTICLE 1 — REAL")
print("BM :", timeit.timeit(lambda: boyer_moore_search(text1, real_sub), number=N))
print("KMP:", timeit.timeit(lambda: kmp_search(text1, real_sub), number=N))
print("RK :", timeit.timeit(lambda: rabin_karp_search(text1, real_sub), number=N))

print("\nARTICLE 1 — FAKE")
print("BM :", timeit.timeit(lambda: boyer_moore_search(text1, fake_sub), number=N))
print("KMP:", timeit.timeit(lambda: kmp_search(text1, fake_sub), number=N))
print("RK :", timeit.timeit(lambda: rabin_karp_search(text1, fake_sub), number=N))

print("\nARTICLE 2 — REAL")
print("BM :", timeit.timeit(lambda: boyer_moore_search(text2, real_sub), number=N))
print("KMP:", timeit.timeit(lambda: kmp_search(text2, real_sub), number=N))
print("RK :", timeit.timeit(lambda: rabin_karp_search(text2, real_sub), number=N))

print("\nARTICLE 2 — FAKE")
print("BM :", timeit.timeit(lambda: boyer_moore_search(text2, fake_sub), number=N))
print("KMP:", timeit.timeit(lambda: kmp_search(text2, fake_sub), number=N))
print("RK :", timeit.timeit(lambda: rabin_karp_search(text2, fake_sub), number=N))
