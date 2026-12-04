# Вариант 2. Парсинг CSV-отчёта по продажам
# Студент: ____________  Группа: ____________

SALES_FILE = "sales.csv"
SEPARATOR = ";"
BONUS_THRESHOLD = 1000  # Источник ставки премии — уточнить у автора
BONUS_RATE = 0.1        # Источник ставки премии — уточнить у автора


def read_rows(path):
    """Читает файл и возвращает строки без заголовка."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = f.read()
    except FileNotFoundError:
        print(f"Ошибка: файл {path} не найден.")
        return 
    
    lines = data.splitlines()
    if len(lines) < 2:
        return   # Защита от пустого файла или файла только с заголовком
    return lines[1:]


def parse_row(line):
    """Парсит одну строку CSV в словарь."""
    cells = line.split(SEPARATOR)
    
    # Проверка на достаточное количество колонок
    if len(cells) < 4:
        raise ValueError(f"Недостаточно колонок в строке: {line}")
    
    manager = cells.strip()
    date = cells.strip()
    product = cells.strip()
    
    try:
        revenue = float(cells)
    except ValueError:
        raise ValueError(f"Некорректное значение выручки: {cells}")
    
    return {
        "manager": manager,
        "date": date,
        "product": product,
        "revenue": revenue
    }


def group_by_manager(rows):
    """Группирует выручку по менеджерам."""
    acc = {}
    for r in rows:
        m = r["manager"]
        if m not in acc:
            acc[m] = 0.0
        acc[m] += r["revenue"]
    return acc


def bonus_for(rev):
    """Считает премию на основе констант."""
    if rev > BONUS_THRESHOLD:
        return rev * BONUS_RATE
    return 0.0


def print_report(acc):
    """Печатает сводный отчёт."""
    for m, rev in acc.items():
        b = bonus_for(rev)
        print(f"{m}: выручка {rev:.2f}, премия {b:.2f}")


def write_totals(acc, path):
    """Записывает итоги в CSV."""
    with open(path, "w", encoding="utf-8") as f:
        # Используем writelines для эффективности и соответствия линтеру
        f.writelines(f"{m};{rev:.2f}\n" for m, rev in acc.items())


def main():
    """Точка входа."""
    try:
        lines = read_rows(SALES_FILE)
        rows = [parse_row(l) for l in lines]
        acc = group_by_manager(rows)
        print_report(acc)
        write_totals(acc, "totals.csv")
    except FileNotFoundError:
        print("Ошибка: файл sales.csv не найден. Проверьте путь.")
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")


if __name__ == "__main__":
    main()


# --- Неиспользуемые функции (оставлены для совместимости с заданием) ---
def top_managers(acc, n):
    sorted_m = sorted(acc.items(), key=lambda kv: kv, reverse=True)
    return sorted_m[:n]


def monthly_split(rows):
    by_month = {}
    for r in rows:
        month = r["date"][:7]
        if month not in by_month:
            by_month[month] = 0.0
        by_month[month] += r["revenue"]
    return by_month


def revenue_by_product(rows):
    acc = {}
    for r in rows:
        p = r["product"]
        if p not in acc:
            acc[p] = 0.0
        acc[p] += r["revenue"]
    return acc


def average_check(rows):
    if not rows:
        return 0.0
    return sum(r["revenue"] for r in rows) / len(rows)


def managers_above(rows, threshold):
    acc = group_by_manager(rows)
    return {m: v for m, v in acc.items() if v > threshold}


def format_money(value):
    return f"{value:.2f} руб."


def add_bonus_row(acc, path):
    with open(path, "a", encoding="utf-8") as f:
        for m, rev in acc.items():
            b = bonus_for(rev)
            f.write(f"{m};бонус;{b:.2f}\n")


def report_header(title):
    line = "=" * (len(title) + 4)
    return line + "\n" + title + "\n" + line
