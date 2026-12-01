import operator

with open("day_one/input", encoding="utf-8") as f:
    text = f.read()

num_list = [int(num) for num in text.split("\n") if num.isdigit()]
id_dict: dict[int, int] = {}

for num in num_list:
    if num in id_dict:
        id_dict[num] += 1
    else:
        id_dict[num] = 1

id_dict = dict(sorted(id_dict.items(), key=operator.itemgetter(1)))

values = list(id_dict.keys())
value = values[-1] * values[-2] * values[-3]
print(value)

value = values[0] * values[1] * values[2]
print(value)
