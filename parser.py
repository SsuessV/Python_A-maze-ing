import random

def parse_config(content: str) -> dict:
	parsed = {}

	for line in content.splitlines():
		key, value = line.split("=")
		parsed[key] = value

	return parsed

def main():
	with open("config.txt", "r") as file:
		content = file.read()

	config = parse_config(content)

if __name__ == "__main__":
    main()