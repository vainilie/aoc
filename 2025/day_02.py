import sys

# ─── Day 2 Gift Shop ────────────────────────────────────────────────────
from rich import print
test_file = "day_02_test.txt"
input_file = "day_02_input.txt"

def get_data(file_name):
	with open(file_name) as file:
		data = file.read()

	ranges = [x.strip() for x in data.split(",")]
	return ranges

def duplicated_num(num):
	numm = str(num)
	if len(numm) % 2 == 0:
		div = len(numm)//2
		fin = div-1
		half1 = numm[0:div]
		half2 = numm[div:]
		if half1 == half2:
			return False
	return True

def repeated_num(num):
	numm = str(num)
	valid = True
	rang = range(1, len(numm))
	for x in rang:
		if numm.count(numm[0:x]) == len(numm)/x:
			valid = False
	return valid

def calcular(file_name):
	ranges = get_data(file_name)
	numbers = []
	for x in ranges:
		rang = x.split("-")
		seq = range(int(rang[0]),int(rang[1])+1,1)
		for n in seq:
			if repeated_num(n) is False:
				numbers.append(n)

	print(sum(numbers))
if len(sys.argv) > 1 and sys.argv[1]== "t":
	calcular(test_file)
else:
	calcular(input_file)
