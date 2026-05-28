import math

lang = "uk"

RESET = "\033[0m"
RED = "\033[31m"
BLUE = "\033[34m"
GREEN = "\033[32m"

def color(text, color_code):
    return f"{color_code}{text}{RESET}"

def format_number(value):
    if value == int(value):
        return str(int(value))
    return str(round(value, 2)).replace(".", ",")

messages = {
    "uk": {
        "input": "Введіть сторони трикутника a, b, c: ",
        "error": "Некоректні дані!",
        "exists": "Трикутник з сторонами {a}, {b}, {c} існує.",
        "not_exists": "Трикутник з сторонами {a}, {b}, {c} не існує.",
        "right": "Трикутник є прямокутним",
        "not_right": "Трикутник не є прямокутним",
        "hypotenuse": "Гіпотенуза: {value}",
        "cathetus1": "Катет1: {value}",
        "cathetus2": "Катет2: {value}"
    }
}

text = messages[lang]

try:
    values = input(text["input"]).replace(",", ".").split()

    if len(values) != 3:
        print(color(text["error"], RED))
    else:
        a, b, c = map(float, values)

        a_text = color(format_number(a), RED)
        b_text = color(format_number(b), BLUE)
        c_text = color(format_number(c), RED)

        if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
            print(text["not_exists"].format(a=a_text, b=b_text, c=c_text))
        else:
            print(text["exists"].format(a=a_text, b=b_text, c=c_text))

            sides = sorted([a, b, c])
            cathetus1 = sides[0]
            cathetus2 = sides[1]
            hypotenuse = sides[2]

            if math.isclose(cathetus1 ** 2 + cathetus2 ** 2, hypotenuse ** 2):
                print(color(text["right"], BLUE))
                print(text["hypotenuse"].format(value=color(format_number(hypotenuse), RED)))
                print(text["cathetus1"].format(value=color(format_number(cathetus1), RED)))
                print(text["cathetus2"].format(value=color(format_number(cathetus2), RED)))
            else:
                print(color(text["not_right"], RED))

except ValueError:
    print(color(text["error"], RED))