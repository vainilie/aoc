import sys

# ─── Day 3 Lobby ──────────────────────────────────────────────────────────────


from rich import print

test_file = "day_03_test.txt"
input_file = "day_03_input.txt"


def get_data(file_name) -> list[str]:
	with open(file_name) as file:
		data = file.readlines()

	content = [x.strip() for x in data]
	return content


def each(init, leng, numm) -> tuple[int, int]:
	mas = 0
	pos = 0
	for x in range(init, leng):
		if int(numm[x]) > mas:
			mas = int(numm[x])
			pos = x
	print(mas,pos)
	return mas, pos


def get_high(num, digits) -> int:
	numm = str(num)
	leng = len(numm) - digits + 1
	numbers = []
	indx = 0

	while indx != digits:
		if indx == 0:
			mas, pos_a = each(0, leng + indx, numm)
		else:
			mas, pos_a = each(pos_a + 1, leng + indx, numm)
		numbers.append(mas)
		indx += 1
	num = int("".join(str(num) for num in numbers))
	print(num)
	return num


def get_higher(num) -> str:
	numm = str(num)

	print(num, len(numm))
	a = 0
	pos_a = 0
	b = 0
	range1 = range(0, len(numm) - 1)
	for x in range1:
		if int(numm[x]) > a:
			a = int(numm[x])
			pos_a = x
	range2 = range(pos_a + 1, len(numm))

	for x in range2:
		if int(numm[x]) > b:
			b = int(numm[x])
	return f"{a}{b}"


def calculate(file_name) -> int:
	content = get_data(file_name)
	suma = 0
	for x in content:
		suma += int(get_high(x, 12))
	return suma


if len(sys.argv) > 1 and sys.argv[1] == "t":
	print(calculate(test_file))
else:
	print(calculate(input_file))
