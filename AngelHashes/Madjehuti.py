# The Hash 
import random
# Angelic Names
Rotor_I = ["M", "A", "D", "J", "E", "H", "U", "T", "I", "G", "N", "D", "Z", "M", "A", "E", "Q", "R", "S", "M", "U", "V", "W", "B", "Y", "D", "k", "t", "e", "h", "s", "p"]
Rotor_II = ["Z", "T", "U", "X", "E", "C", "S", "N", "L", "I", "I", "K", "G", "N", "O", "Y", "Q", "H", "Z", "H", "U", "J", "L", "X", "P", "I", "k", "t", "e", "h", "s", "p"]
Rotor_III = ["Z", "D", "A", "L", "M", "E", "S", "W", "R", "J", "Z", "S", "O", "M", "J", "P", "E", "A", "Y", "E", "A", "Z", "F", "V", "S", "A", "k", "t", "e", "h", "s", "p"]
Rotor_IV = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "T", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z", "k", "t", "e", "h", "s", "p"]

TWIST = ["A", "M", "D", "J", "E", "H", "U", "T", "I"]

# REPLACEMENT ALPHABET DICTIONARY
Angel_dict = {"A": "A", "B": "B", "C": "C", "D": "D", "E": "E", "F": "F", "G": "G", "H": "H",
           "I": "I", "J": "J", "K": "K", "L": "L", "M": "M", "N": "N", "O": "O", "P": "P",
           "Q": "Q", "R": "R", "S": "S", "T": "T", "U": "U", "V": "V", "W": "W", "X": "X",
           "Y": "Y", "Z": "Z", "k": ":", "t": "?", "e": ";", "h": '"', "s": "!", "p": "'"}


def Madjehuti_Hash(message, cipher):
   print(f"Madjehuti received the message: {message} with the cipher: {cipher}")
   
   internal_cipher = int(cipher)
   turns = sum(int(digit) for digit in str(internal_cipher))
   digits = [int(digit) for digit in str(internal_cipher)]

   while turns > 31:
      turns = turns % 31
   internal_message = str(message)
   print(turns)

   # Turning the message of chars into numbers
   angelic_answer = []
   key = []

   i = 0

   for char in internal_message:
      number = ord(char)
      test = digits[i % len(digits)]
      number = number + test
      
      number = number + turns

      while number > 31:
         number = number % 31

      rotor_1_index = number + i
      rotor_2_index = number - i
      rotor_3_index = number + (i + 1)
      rotor_4_index = number + (i * 3)

      while rotor_1_index > 31:
         rotor_1_index = rotor_1_index % 31

      if rotor_2_index < 0:
         rotor_2_index = 0

      while rotor_2_index > 31:
         rotor_2_index = rotor_2_index % 31
      while rotor_3_index > 31:
         rotor_3_index =rotor_3_index % 31

      while rotor_4_index > 31:
         rotor_4_index = rotor_4_index % 31

      
      rotor_I_answer = Rotor_I[rotor_1_index]
      rotor_II_answer = Rotor_II[rotor_2_index]
      rotor_III_answer = Rotor_III[rotor_3_index]
      rotor_IV_answer = Rotor_IV[rotor_4_index]

      # Twist
      number1 = random.randint(0, (len(TWIST) - 1))
      number2 = random.randint(0, (len(TWIST) - 1))

      if number1 == number2:
         twist_index = random.randint(0, (len(TWIST) - 1))
         new = TWIST[twist_index]
         angelic_answer.append(new)
         key.append(twist_index)

      angelic_answer.append(rotor_IV_answer)
      angelic_answer.append(rotor_I_answer)
      angelic_answer.append(rotor_III_answer)
      angelic_answer.append(rotor_II_answer)

      i = i + 1

   for item in angelic_answer:
       print(item)
   if len(key) > 0:
      print(key)

   for i, ch in enumerate(angelic_answer):
         angelic_answer[i] = Angel_dict.get(ch, ch)
# get key into a format to send
   key_send = ", ".join(str(k) for k in key)
   
   angelic_answer.append(key_send)
   return angelic_answer