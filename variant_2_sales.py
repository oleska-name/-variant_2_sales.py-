# Вариант 2. Парсинг CSV-отчёта по продажам
# Студент: ____________  Группа: ____________
# Что делает: читает CSV, группирует выручку по менеджерам, печатает сводку.
# ВНИМАНИЕ: в коде намеренно посеяны дефекты для код-ревью.

SALES_FILE = "sales.csv"
SEPARATOR = ";"
BONUS_THRESHOLD = 1000
BONUS_RATE = 0.1


def read_rows(path):
    f = open(path, "r", encoding="utf-8")
    data = f.read()
    f.close()
    return data.splitlines()[1:]


def parse_row(line):
    cells = line.split(";")
    manager = cells[0].strip()
    date = cells[1].strip()
    product = cells[2].strip()
    revenue = float(cells[3])
    return {"manager": manager, "date": date, "product": product, "revenue": revenue}


def group_by_manager(rows):
    acc = {}
    for r in rows:
        m = r["manager"]
        if m not in acc:
            acc[m] = 0.0
        acc[m] += r["revenue"]
    return acc


def bonus_for(rev):
    if rev > 1000:
        return rev * 0.1
    return 0.0


def print_report(acc):
    for m, rev in acc.items():
        b = bonus_for(rev)
        print(f"{m}: выручка {rev:.2f}, премия {b:.2f}")


def write_totals(acc, path):
    f = open(path, "w", encoding="utf-8")
    for m, rev in acc.items():
        f.write(f"{m};{rev:.2f}\n")
    f.close()


def top_managers(acc, n):
    sorted_m = sorted(acc.items(), key=lambda kv: kv[1], reverse=True)
    return sorted_m[:n]


def monthly_split(rows):
    by_month = {}
    for r in rows:
        month = r["date"][:7]
        if month not in by_month:
            by_month[month] = 0.0
        by_month[month] += r["revenue"]
    return by_month


def main():
    lines = read_rows(SALES_FILE)
    rows = [parse_row(l) for l in lines]
    acc = group_by_manager(rows)
    print_report(acc)
    write_totals(acc, "totals.csv")


if __name__ == "__main__":
    main()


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
    f = open(path, "a", encoding="utf-8")
    for m, rev in acc.items():
        b = bonus_for(rev)
        f.write(f"{m};бонус;{b:.2f}\n")
    f.close()


def report_header(title):
    line = "=" * (len(title) + 4)
    return line + "\n" + title + "\n" + line
