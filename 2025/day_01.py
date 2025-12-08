# ─── Day 1 Secret Entrance ────────────────────────────────────────────────────
from rich import print
file_name = "day_01_input.txt"
with open(file_name) as file:
        data = [line.strip() for line in file]

dial = 50
zero = 0
# print("The dial starts by pointing at", dial)

# ─── First Part ───────────────────────────────────────────────────────────────


for rotation in data:
        string = " "
        direction = rotation[0]
        distance = int(rotation[1:])
        dial = dial - distance if direction == "L" else dial + distance
        while dial >= 100:
                dial -= 100


        while dial <0:
                dial +=100

        if dial == 0:
                zero +=1
                string = "*"
        # print(f"{string} The dial is rotated {rotation} to point at {dial}.")

#print(f"The dial points at O {zero} times.")
# ─── Second Part ──────────────────────────────────────────────────────────────


zero = 0
dial = 50
#print("The dial starts by pointing at", dial)

for rotation in data:
        string = " "
        zero_ = 0
        reached=False
        direction = rotation[0]
        distance = int(rotation[1:])
        distance_zeros = distance // 100
        new_distance = distance % 100
        dial1=dial
        dial = dial - new_distance if direction == "L" else dial + new_distance
        #print(f"debug: {dial1}, {dial}, {distance}, {new_distance}, {distance_zeros}")
        if dial > 100:
                zero_ += 1
        if dial < 0 and dial1 != 0:
                zero_ += 1
        while dial >= 100:
                dial -= 100

        while dial <0:
                dial +=100

        if dial == 0:
                zero +=1
                string = "!"

        zero_ += distance_zeros
        zero += zero_
        string2=" "
        if zero_ > 0:
                string2 = "*"

        #print(f"{string}{string2} The dial is rotated {rotation} to point at {dial}; it points at O {zero_} times.")

print(f"The dial points at O {zero} times.")
