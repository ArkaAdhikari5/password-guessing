import random
easy_words = ["apple", "train","tiger","monkey","india"]
medium_words = ["python", "bottle", "monkey", "planet", "laptop"]
hard_words = ["elephant", "diamond", "umbrella", "computer", "mountain"]

print("welcome to the password gussing game")
print("choose a difficulty level: east, medium, hard")
level = input("Enter difficulty: ").lower()
if level == "easy":
  secret = random.choice(easy_words)
elif level == "medium":
  secret = random.choice(medium_words)
elif level == "hard":
  secret = random.choice(hard_words)
else:
  print("Invalid choice , Defaulting to easy level")
  secret = random.choice(easy_words)
attemps = 0
print("\n Guess the secret password")
while True:
  guess = input("Input your guess: ").lower()
  attemps += 1

  if guess == secret:
    print("congrats! you guested it in {attemps} attemps.")
    break
  hint = ""
  for i in range (len(secret)):
    if i< len(guess) and guess[i] == secret[i]:
      hint += guess[i]
  else:
    hint += "- "
    print("Hint" + hint )

print("game over")


