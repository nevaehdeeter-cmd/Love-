import random

rengoku_lines = [
    "Set your heart ablaze!",
    "Delicious!",
    "No matter how many people you may lose, you have no choice but to go on living.",
    "I will fulfill my duty!",
    "Don’t give up. Believe in yourself!"
]

tengen_lines = [
    "Let’s make this extravagant!",
    "Flamboyant as always!",
    "It’s a festival every day for me!",
    "We have to be flashy!",
    "You'll need sound techniques to keep up with me!"
]

def rengoku_says():
    return random.choice(rengoku_lines)

def tengen_says():
    return random.choice(tengen_lines)

print("Demon Slayer Character Chat: Rengoku & Tengen\n")
for i in range(5):
    print(f"Rengoku: {rengoku_says()}")
    print(f"Tengen: {tengen_says()}")
