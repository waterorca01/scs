
import scs


coins = 100
eggs = []
base_level = 1

egg_types = {
    "Common Egg": (25, 50),
    "Rare Egg": (75, 150),
    "Epic Egg": (150, 350),
    "Legendary Egg": (400, 900),
    "Mythic Egg": (1000, 2500)
}

def show_status():
    print("\n====== YOUR BASE ======")
    print("Coins:", coins)
    print("Base level:", base_level)
    print("Eggs:", eggs if eggs else "Empty")

def find_egg():
    global coins

    name = random.choice(list(egg_types.keys()))
    price, reward = egg_types[name]

    print("\nYou found a", name)
    print("It costs", price, "coins to hatch.")

    choice = input("Buy it? (yes/no): ").lower()

    if choice == "yes" and coins >= price:
        coins -= price
        eggs.append(name)
        print("You got a", name, "!")
    elif choice == "yes":
        print("Not enough coins!")
    else:
        print("You left the egg behind.")

def hatch_egg():
    global coins

    if not eggs:
        print("You have no eggs!")
        return

    egg = eggs.pop(0)
    reward = egg_types[egg][1]
    coins += reward

    print("\nYou hatched:", egg)
    print("You earned", reward, "coins!")

def steal_egg():
    global coins

    if random.random() < 0.5:
        name = random.choice(list(egg_types.keys()))
        eggs.append(name)
        print("\nSUCCESS! You stole a", name)
    else:
        print("\nYou got caught!")
        loss = min(coins, 30)
        coins -= loss
        print("You lost", loss, "coins.")

def upgrade_base():
    global coins, base_level

    cost = base_level * 200

    print("Upgrade cost:", cost)

    if coins >= cost:
        coins -= cost
        base_level += 1
        print("Your base is now level", base_level)
    else:
        print("You need more coins!")

def random_event():
    global coins

    event = random.randint(1, 5)

    if event == 1:
        print("\nBONUS! You found 50 coins!")
        coins += 50
    elif event == 2:
        print("\nA mysterious egg appeared!")
        eggs.append("Epic Egg")
    elif event == 3:
        print("\nYour base is under attack!")
        if base_level < 3 and coins >= 25:
            coins -= 25
            print("You paid 25 coins to defend it.")
        else:
            print("Your base survived!")
    elif event == 4:
        print("\nLucky day! You found 100 coins!")
        coins += 100
    else:
        print("\nNothing happened.")

print("==========================")
print("      STEAL AN EGG")
print("==========================")
print("Welcome to your egg empire!")

while True:
    print("\n========== MENU ==========")
    print("1. Find eggs")
    print("2. Hatch eggs")
    print("3. Steal an egg")
    print("4. Upgrade base")
    print("5. View base")
    print("6. Random event")
    print("7. Quit")

    choice = input("\nChoose an action: ")

    if choice == "1":
        find_egg()
    elif choice == "2":
        hatch_egg()
    elif choice == "3":
        steal_egg()
    elif choice == "4":
        upgrade_base()
    elif choice == "5":
        show_status()
    elif choice == "6":
        random_event()
    elif choice == "7":
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice!")

    time.sleep(0.5)
