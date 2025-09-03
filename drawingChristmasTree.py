from pathlib import Path


def build_tree_lines(floors: int) -> list[str]:
    if floors < 1:
        raise ValueError("Количество этажей должно быть >= 1")

    lines = []
    # ширина последнего этажа
    max_stars = 1 + 4 * floors
    max_width = len(" ".join(["*"] * max_stars)) + 2  # +2 на '@' и пробел

    # вершина
    lines.append("W".center(max_width))
    lines.append("*".center(max_width))

    # этажи
    for i in range(1, floors + 1):
        stars_count = 1 + 4 * i
        stars = " ".join(["*"] * stars_count)
        if i % 2 == 1:  # нечётный этаж: @ слева
            row = "@ " + stars
        else:           # чётный этаж: @ справа
            row = stars + " @"
        lines.append(row.center(max_width))

    # ствол
    trunk = "TTTTT".center(max_width)
    lines.append(trunk)
    lines.append(trunk)

    return lines


def main():
    floors = int(input("Введите количество этажей: "))
    output = input("Введите имя файла (например, tree.txt): ")

    lines = build_tree_lines(floors)
    Path(output).write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Ёлка сохранена в {output}")


if __name__ == "__main__":
    main()
