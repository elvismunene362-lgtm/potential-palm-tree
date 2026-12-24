import random
print("----------------------------------------------------")
print()
print("       Welcome to jargon jumble!        ")
print("     A tech-themed Word Scramble game    ")
print()
print("----------------------------------------------------")

words = ["guardrail",
         "network","javascript",
         "system","security"]
chosen_word = random.choice(words)
list_chosen_word = list(chosen_word)
scrambled_word = list_chosen_word.copy()
random.shuffle(scrambled_word)
scrambled_word = "".join(scrambled_word)

print()
print(f"scrambled word: {scrambled_word.upper()}")
print()
user_input = input(" Type a guess or type 'skip' to skip the word: ")
user_input = user_input.strip().lower()

if user_input == "skip":
  print(f"Skipped: The word was {chosen_word}")
elif user_input == chosen_word:
  print(f"✅Correct")
else:
  print(f"Sorry the word was {chosen_word}")