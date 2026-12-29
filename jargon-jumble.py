import random
print("----------------------------------------------------")
print()
print("       Welcome to jargon jumble!        ")
print("     A tech-themed Word Scramble game    ")
print()
print("----------------------------------------------------")

num_ROUNDS = 5
current_round = 1

words = [("guardrail", "We have added ___ on our AI agents to guide them on what they should do and not do."),
           ("network", "A group of interconnected computers form a computer ____."),
           ("javascript", "I used ___ to add interactivity on my HTML and CSS website."),
           ("system", "____ design is the process of creating an overview of how a software product will look like."),
           ("security", "web___ is the act of protecting web apps and websites from cyber attacks."),
           ("linux", "__is an open source operating system created by linus torvalds."),
           ("agents", "AI models that use tools to finish or do a task are called __."),
           ("context", "If you do not give your agent enough ___ it will not be able to deliver reliable results.")]
used = []

while current_round <= num_ROUNDS:
  chosen_word = random.choice(words)
  while chosen_word in used:
    chosen_word = random.choice(words)
  word, hint = chosen_word
  list_chosen_word = list(word)
  scrambled_word = list_chosen_word.copy()
  random.shuffle(scrambled_word)
  scrambled_word = "".join(scrambled_word)

  used.append(chosen_word)
  print()
  print(f"Round: {round}")
  print(f"scrambled word: {scrambled_word.upper()}")
  print()

  user_input = input(" Type a guess / type 'hint' / type 'skip' / type 'quit': ").strip().lower()

  if user_input == "hint":
    print(f"Hint : {hint}")
    user_input = input("Type a guess or type 'skip' to skip the word: ").strip().lower()
    
  if user_input == "skip":
    print(f"Skipped: The word was {word}")
  elif user_input == "quit":
    print("Sad to see you go! Come by again when you are ready.")
    break
  elif user_input == word:
    print(f"✅Correct")
  else:
    print(f"Sorry the word was {word}")
  current_round += 1