from core.brain import Brain

brain = Brain()

while True:
    text = input("You: ")
    print("AI:", brain.process(text))