import random
import string

def generate_random_test_file(filename="regex_test.txt", num_lines=1000, max_len=15):
    # Characters to pull from (letters, digits, spaces, hyphens)
    chars = string.ascii_letters + string.digits + "  -"
    
    with open(filename, "w", encoding="utf-8") as f:
        for _ in range(num_lines):
            length = random.randint(1, max_len)
            line = "".join(random.choice(chars) for _ in range(length))
            f.write(line + "\n")

generate_random_test_file()
