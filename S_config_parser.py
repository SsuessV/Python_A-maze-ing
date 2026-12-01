import random

def string_to_dict(content: str) -> dict:
	"""Convert configuration text into a dictionary.

    The content is received as a single string from file.read().
    """
	pairs = {}

	for line in content.splitlines():
		key, value = line.split("=")
		pairs[key] = value

	return pairs


def convert_values(pairs: dict) -> dict:
	"""convert the values in dict pairs from string to int"""
	converted_pairs = {}

	for key, value in pairs.items():

		if key == "WIDTH":
			int_wid = int(value)
			converted_pairs[key] = int_wid

		elif key == "HEIGHT":
			int_hei = int(value)
			converted_pairs[key] = int_hei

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
#handle these two keys
		elif key == "OUTPUT_FILE"

		elif key == "PERFECT":
			if == True:
			elif == False:
	
	return converted_pairs


def parse_config(filename) -> dict:
	"""Assemble all the above functions"""
	with open(filename, "r") as file:
		content = file.read()

	pair = string_to_dict(content)
	config = convert_values(pair)

	return config

if __name__ == "__main__":
    config = parse_config("config.txt")