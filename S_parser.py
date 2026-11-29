import random
#when u read, the read file gets stored into 1 string
#process each line and then return dict of key=value pairs
def string_to_dict(content: str) -> dict:
	pairs = {}

	for line in content.splitlines():
		key, value = line.split("=")
		pairs[key] = value

	return pairs
#in the keyvalue pairs u convert the values into int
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
#handle these two keys
		elif key == "OUTPUT_FILE"

		elif key == "PERFECT":
			if == True:
			elif == False:
	
	return converted_pairs
#u call all the above functions into this
def parse_config(filename) -> dict:
	with open(filename, "r") as file:
		content = file.read()

	pair = string_to_dict(content)
	config = convert_values(pair)

	return config

if __name__ == "__main__":
    config = parse_config("config.txt")