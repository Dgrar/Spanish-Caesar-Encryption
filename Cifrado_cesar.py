import colorama

"""
	--- CAESAR CODE WITH SPANISH ALPHABET ---
"""


colorama.init(autoreset= True)

letters_indexed = {
    "A": 1,
    "B": 2,
    "C": 3,
    "D": 4,
    "E": 5,
    "F": 6,
    "G": 7,
    "H": 8,
    "I": 9,
    "J": 10,
    "K": 11,
    "L": 12,
    "M": 13,
    "N": 14,
    "Ñ": 15,
    "O": 16,
    "P": 17,
    "Q": 18,
    "R": 19,
    "S": 20,
    "T": 21,
    "U": 22,
    "V": 23,
    "W": 24,
    "X": 25,
    "Y": 26,
    "Z": 27
}
numbers_to_letters = {v: k for k, v in letters_indexed.items()}

last_encryption = None

def encrypt(text: str, key: int):
	global last_encryption
	last_encryption = text
	message_encrypted = []
	for letter in text.upper():
		if letter in letters_indexed:
			new_index = (letters_indexed[letter] + key - 1) % 27 + 1
			message_encrypted.append(numbers_to_letters[new_index])
		else:
			message_encrypted.append(" ") 
	for i in range(1, len(message_encrypted)):
		if message_encrypted[i] != " ":
			message_encrypted[i] = message_encrypted[i].lower()

	encrypted_string = "".join(message_encrypted)

	return encrypted_string

def decrypt(text: str, key: int):
    message_decrypted = []
    for letter in text.upper():
        if letter in letters_indexed:

            new_index = (letters_indexed[letter] - key - 1) % 27 + 1
            message_decrypted.append(numbers_to_letters[new_index])
        else:
            message_decrypted.append(" ")
    for i in range(1, len(message_decrypted)):
        if message_decrypted[i] != " ":
            message_decrypted[i] = message_decrypted[i].lower()
    return "".join(message_decrypted)

def check_if_not_nums(text: str):
	for letter in text:
		try:
			int(letter)
			if letter != " ":
				return False
		except ValueError:
			pass
	return True
            
def check_if_num(text: str):
	return text.isdigit()

def check_mode():
	global mode
	has_encrypted = False
	while not has_encrypted:
		mode = input(colorama.Fore.LIGHTBLUE_EX + "Do you want to 1-encrypt or 2-decrypt: ")
		if mode.lower() == "encrypt" or mode.lower() == "decrypt" or mode == "2" or mode == "1":
			has_encrypted = True
		else:
			print("Choose one of the 2 options")
		
def do_encryption():
	if mode.lower() == "encrypt" or mode == "1":
		is_full_letter = False
		while not is_full_letter:
			message = input(colorama.Fore.RESET + "Tell me what you want to encrypt: ")
			is_full_letter = check_if_not_nums(message)
			if not is_full_letter:
				print("Choose a phrase without numbers or symbols")
		is_num = False
		while not is_num:
			changes_num = input("Tell me how many places do you want to move the letters: ")
			is_num = check_if_num(changes_num)
			if is_num == False:
				print("Choose an integer")
		
		print(f"{colorama.Fore.GREEN}Encrypted: {colorama.Style.BRIGHT}{encrypt(message, int(changes_num))}")

	elif mode.lower() == "deencrypt" or mode == "2":
		if last_encryption != None:
			does_last = input(colorama.Fore.RESET +  "¿Do you want to decrypt the last message?: ")
			if does_last.lower() == "yes" or does_last.lower() == "y":
				print(f"Decrypted: {last_encryption}")
				return
		is_full_letter = False
		while not is_full_letter:
			message = input(colorama.Fore.RESET + "Tell me what you want to decrypt: ")
			is_full_letter = check_if_not_nums(message)
			if not is_full_letter:
				print("Choose a phrase without numbers or symbols")
		is_num = False
		while not is_num:
			changes_num = input("Tell me how many places do you want to move the letters: ")
			is_num = check_if_num(changes_num)
			if is_num == False:
				print("Choose an integer")
		print(f"{colorama.Fore.GREEN}Decrypted:{colorama.Style.BRIGHT} {decrypt(message, int(changes_num))}")

	
def do_full_encryption():
	check_mode()
	do_encryption()

	repeats = input(colorama.Fore.RESET + "Do you want to repeat?: ")

	if repeats.lower() == "yes" or repeats.lower() == "y":
		do_full_encryption()
	else:
		print(colorama.Fore.LIGHTRED_EX + colorama.Style.DIM + "Bye")
		exit

print(colorama.Fore.RED + colorama.Style.BRIGHT +"\t Welcome to the Caesar Code cipher machine \n (This machine uses the spanish alphabet, so it has a letter after n called -eñe-)")
do_full_encryption()




