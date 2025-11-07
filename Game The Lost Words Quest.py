print("Welcome to The Lost Words Quest!")
print("""🧩 Game Concept:
A short, intense word adventure!
The player must answer three word challenges correctly in a row to win.
⚠️ One mistake — and the game ends instantly.""")

print("""🗺️ Stages:
🔹 Stage 1 – The Gate of Meanings
""")
word1 = input("Question: What is the synonym of “happy”? \n").lower()
if word1 == "joyful":
    print("Correct! You may proceed to Stage 2.")
    print("""🔹 Stage 2 – The Bridge of Antonyms
""")
    word2 = input("Question: What is the antonym of “cold”? \n").lower()
    if word2 == "hot":
        print("Correct! You may proceed to Stage 3.")
        print("""🔹 Stage 3 – The Tower of Anagrams
""")
        word3 = input("Question: What is the plural of “child”? \n").lower()
        if word3 == "children":
            print("""🎉 Congratulations, word master!
  You passed every challenge and completed The Lost Words Quest!
   “The wisdom of words is your greatest treasure.”""")
        else:
            print("Incorrect! The correct answer was 'children'. Game Over.")
    else:
        print("You chose poorly… The gate closes forever. GAME OVER.")