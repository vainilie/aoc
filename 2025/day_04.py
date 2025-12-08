import sys

# ─── Day 4 Printing ──────────────────────────────────────────────────────────────


from rich import print

test_file = "day_04_test1.txt"
input_file = "day_04_input.txt"


def get_data(file_name) -> list[str]:
    with open(file_name) as file:
        data = file.readlines()

    content = [x.strip() for x in data]
    print(content)
    return content

def strip_str(stri:str):
    data = [x for x in stri]
    return data
def rangg(y, width):
    if y == 0:
        start_y =   y
        end_y = y +1
    elif y == width -1:
        start_y = y -1
        end_y = y
    else:
        start_y = y -1
        end_y = y + 1
    return start_y, end_y

def calculate(file_name):
    content = get_data(file_name)
    width = len(content[0])
    height = len(content)
    items = 0
    for x in range(0, width):
        for y in range(0, height):
            is_roll = True
            rolls = 0
            start_y, end_y =rangg(y, width)
            start_x, end_x =rangg(x, height)

            if content[x][y] != "@":
                is_roll = False

            if is_roll:
                rolls += content[x].count("@", start_y,end_y+1)
                if start_x != x:
                    rolls += content[start_x].count("@", start_y,end_y+1)
                if end_x != x:
                    rolls += content[end_x].count("@", start_y,end_y +1)
                if rolls <= 4:
                    items +=1
    return items




def count_rolls(content:list[str]):

    width = len(content[0])
    height = len(content)
    items = 0
    new_collection = []
    for x in range(0, width):
        new_line = ""
        for y in range(0, height):

            is_roll = True
            rolls = 0
            start_y, end_y =rangg(y, width)
            start_x, end_x =rangg(x, height)

            if content[x][y] == ".":
                new_line += "."
                is_roll = False

            if content[x][y] == "x":
                new_line += "x"
                is_roll = False

            if is_roll:
                rolls += content[x].count("@", start_y,end_y+1)
                if start_x != x:
                    rolls += content[start_x].count("@", start_y,end_y+1)
                if end_x != x:
                    rolls += content[end_x].count("@", start_y,end_y +1)
                if rolls <= 4:
                    items +=1
                    new_line += "x"
                else:
                    new_line +="@"
        new_collection.append(new_line)
    return items, new_collection


def calculate2(file_name):
    rolls = 0
    content = get_data(file_name)
    new_rolls, content = count_rolls(content)
    rolls += new_rolls
    iteration = 1
    while new_rolls != 0:
        iteration +=1

        new_rolls, content = count_rolls(content)
        rolls += new_rolls
        print(f"\n--- Iteración {iteration}, encontrados: {new_rolls} ---")
    print(rolls)

if len(sys.argv) > 1 and sys.argv[1] == "t":
    print(calculate2(test_file))
else:
    print(calculate2(input_file))
