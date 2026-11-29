import random

def string_to_dict(content: str) -> dict:
	pairs = {}

	for line in content.splitlines():
		key, value = line.split("=")
		pairs[key] = value

	return pairs

def convert_values(pairs: dict) -> dict:
	converted_pairs = {}

	for key, value in pairs.items():

		if key == "WIDTH":
			int_val = int(value)
			converted_pairs[key] = int_val

		elif key == "HEIGHT":
			int_val = int(value)
			converted_pairs[key] = int_val

		elif key == "ENTRY":
			split_coord = value.split(",")
			str_x, str_y = split_coord
			int_x = int(str_x)
			int_y = int(str_y)
			converted_pairs[key] = (int_x, int_y)

		elif key == "EXIT":
			split_coord = value.split(",")
			str_x, str_y = split_coord
			int_x = int(str_x)
			int_y = int(str_y)
			converted_pairs[key] = (int_x, int_y)

		elif key == "OUTPUT_FILE"

		elif key == "PERFECT=True"

		elif key == "PERFECT=False"


def main():
	with open("config.txt", "r") as file:
		content = file.read()

	pair = string_to_dict(content)
	convert_values(pair)


if __name__ == "__main__":
    main()