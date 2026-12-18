from scs import *
import random


def onAppStart(app):
    app.worldWidth = 2000
    app.worldHeight = 2000

    # Main title screen: the world does not run until START is pressed.
    app.started = False

    app.playerX = 300
    app.playerY = 450
    app.moveX = 0
    app.moveY = 0
    app.speed = 5

    app.eggs = 0
    app.coins = 50
    app.eggRate = 0
    app.coinRate = 1
    app.petBonus = 0
    app.clickPower = 1

    app.petCount = 0
    app.petInventory = []
    app.petCollection = {}
    app.lastPet = 'None'
    app.lastRarity = 'None'
    app.lastVariant = 'None'

    app.inventoryOpen = False
    app.inventoryScroll = 0

    app.petData = [
        ['Chick', 'Common', 1, 'yellow'],
        ['Duckling', 'Common', 1, 'gold'],
        ['Brown Bunny', 'Common', 1, 'saddleBrown'],
        ['Lamb', 'Common', 1, 'white'],
        ['Piglet', 'Common', 1, 'pink'],
        ['Kitten', 'Common', 1, 'gray'],
        ['Puppy', 'Common', 1, 'burlyWood'],
        ['Mouse', 'Common', 1, 'lightGray'],

        ['Fox', 'Uncommon', 2, 'orange'],
        ['Raccoon', 'Uncommon', 2, 'gray'],
        ['Turtle', 'Uncommon', 2, 'green'],
        ['Hedgehog', 'Uncommon', 2, 'sienna'],
        ['Penguin', 'Uncommon', 2, 'lightBlue'],
        ['Squirrel', 'Uncommon', 2, 'chocolate'],
        ['Frog', 'Uncommon', 2, 'limeGreen'],
        ['Panda', 'Uncommon', 2, 'white'],

        ['Red Panda', 'Rare', 4, 'darkOrange'],
        ['Owl', 'Rare', 4, 'brown'],
        ['Deer', 'Rare', 4, 'tan'],
        ['Koala', 'Rare', 4, 'gray'],
        ['Axolotl', 'Rare', 4, 'pink'],
        ['Peacock', 'Rare', 4, 'blue'],
        ['Crocodile', 'Rare', 4, 'darkGreen'],
        ['Flamingo', 'Rare', 4, 'hotPink'],

        ['Phoenix', 'Epic', 8, 'red'],
        ['Unicorn', 'Epic', 8, 'violet'],
        ['Griffin', 'Epic', 8, 'gold'],
        ['Kitsune', 'Epic', 8, 'orange'],
        ['Frost Wolf', 'Epic', 8, 'lightBlue'],
        ['Thunder Bird', 'Epic', 8, 'yellow'],
        ['Crystal Deer', 'Epic', 8, 'cyan'],
        ['Magma Golem', 'Epic', 8, 'orangered'],

        ['Dragon', 'Legendary', 15, 'red'],
        ['Crystal Dragon', 'Legendary', 15, 'cyan'],
        ['Golden Griffin', 'Legendary', 15, 'gold'],
        ['Shadow Panther', 'Legendary', 15, 'purple'],
        ['Celestial Fox', 'Legendary', 15, 'white'],

        ['Galaxy Dragon', 'Mythical', 30, 'purple'],
        ['Void Serpent', 'Mythical', 30, 'black'],
        ['Star Phoenix', 'Mythical', 30, 'gold'],
        ['Cosmic Kitsune', 'Mythical', 30, 'cyan'],
        ['Ancient Guardian', 'Mythical', 30, 'magenta']
    ]

    app.world1PetData = app.petData[:]
    app.world2PetData = [
        ['Star Sprite', 'Common', 5, 'lightYellow'],
        ['Moon Moth', 'Common', 5, 'lavender'],
        ['Comet Cub', 'Common', 5, 'orange'],
        ['Crystal Slime', 'Common', 5, 'cyan'],
        ['Nebula Bunny', 'Uncommon', 9, 'purple'],
        ['Starlight Owl', 'Uncommon', 9, 'lightBlue'],
        ['Meteor Fox', 'Uncommon', 9, 'orangered'],
        ['Prism Turtle', 'Uncommon', 9, 'turquoise'],
        ['Void Hound', 'Rare', 18, 'darkSlateBlue'],
        ['Lunar Stag', 'Rare', 18, 'silver'],
        ['Galaxy Axolotl', 'Rare', 18, 'deepPink'],
        ['Crystal Panther', 'Rare', 18, 'cyan'],
        ['Nebula Dragon', 'Epic', 35, 'blueViolet'],
        ['Comet Griffin', 'Epic', 35, 'gold'],
        ['Astral Phoenix', 'Epic', 35, 'magenta'],
        ['Void Kraken', 'Epic', 35, 'darkMagenta'],
        ['Eclipse Kitsune', 'Legendary', 70, 'indigo'],
        ['Supernova Serpent', 'Legendary', 70, 'orange'],
        ['Prismatic Leviathan', 'Legendary', 70, 'cyan'],
        ['Celestial Golem', 'Legendary', 70, 'white'],
        ['The Star Eater', 'Mythical', 150, 'black'],
        ['Infinity Dragon', 'Mythical', 150, 'blue'],
        ['Cosmic Emperor', 'Mythical', 150, 'gold'],
        ['Eternal Phoenix', 'Mythical', 150, 'magenta']
    ]
    app.world1PetData = app.petData[:]
    app.allPetData = app.world1PetData + app.world2PetData
    app.world2EggTypes = [
        ['NEBULA EGG', 'mediumPurple', 'plum'],
        ['VOID EGG', 'midnightBlue', 'cyan'],
        ['CRYSTAL EGG', 'lightCyan', 'deepSkyBlue']
    ]

    app.world3PetData = [
        ['Snowflake Bunny', 'Common', 20, 'white'],
        ['Gingerbread Pup', 'Common', 20, 'saddleBrown'],
        ['Reindeer Calf', 'Uncommon', 35, 'peru'],
        ['Candy Cane Fox', 'Uncommon', 35, 'crimson'],
        ['Frost Penguin', 'Rare', 65, 'lightBlue'],
        ['Jingle Bell Owl', 'Rare', 65, 'gold'],
        ['Yule Phoenix', 'Epic', 120, 'red'],
        ['Iceflake Dragon', 'Epic', 120, 'cyan'],
        ['Winterfang Wolf', 'Legendary', 250, 'white'],
        ['Aurora Reindeer', 'Legendary', 250, 'limeGreen'],
        ['Santa Dragon', 'Mythical', 500, 'crimson'],
        ['The Christmas Guardian', 'Mythical', 500, 'gold']
    ]
    app.world3EggTypes = [
        ['SNOWFLAKE EGG', 'white', 'lightBlue'],
        ['GINGERBREAD EGG', 'saddleBrown', 'gold'],
        ['CANDY CANE EGG', 'crimson', 'white']
    ]
    app.allPetData = app.world1PetData + app.world2PetData + app.world3PetData
    app.world3Unlocked = False
    app.world3BossDefeated = False
    app.world3BossHealth = 12

    # Hats are permanent collectibles. Santa Hat is equipped by default.
    app.hatMenuOpen = False
    app.hats = [
        ['Santa Hat', 0, True],
        ['Elf Hat', 500, False],
        ['Reindeer Antlers', 1500, False],
        ['Snowman Hat', 3000, False],
        ['Golden Crown', 10000, False],
        ['Frost Crown', 25000, False]
    ]
    app.equippedHat = 'Santa Hat'

    for pet in app.allPetData:
        app.petCollection[pet[0]] = 0

    app.indexOpen = False

    app.secretEgg = None
    app.secretEggTimer = 0
    app.arloFound = False
    app.arloIncome = 10000

    # World 2's second hidden SECRET GOD.
    app.eliEgg = None
    app.eliEggTimer = 0
    app.eliFound = False
    # ELI is the strongest secret pet in the entire game.
    app.eliIncome = 1000000000

    # World 3's hidden burger pet, Egan.
    app.eganFound = False
    app.eganSpawn = None
    app.eganSpawnTimer = 0
    app.eganIncome = 100000

    # Garret is trapped in a cage in Christmas Wonderland.
    app.garretX = 650
    app.garretY = 1350
    app.garretTalkedTo = False
    app.petCollection['Egan'] = 0
    app.petCollection['ELI'] = 0

    app.farmX = 250
    app.farmY = 600
    app.hatchTime = 300
    app.farmEggs = []

    app.farmSlots = [
        (190, 555), (250, 555), (310, 555),
        (190, 610), (250, 610), (310, 610),
        (190, 665), (250, 665), (310, 665)
    ]

    app.worldEggs = []
    app.maxWorldEggs = 35
    app.eggSpawnTimer = 0

    for i in range(app.maxWorldEggs):
        app.worldEggs.append([
            random.randint(50, 1950),
            random.randint(50, 1950)
        ])

    app.farmLevel = 0
    app.goldenLevel = 0
    app.clickLevel = 0
    app.shields = 0

    app.farmCost = 10000
    app.goldenCost = 100000
    app.clickCost = 50
    app.shieldCost = 75

    app.luckLevel = 0
    app.luckCost = 5000
    app.hatchCount = 0
    app.hatchesSinceRare = 0
    app.hatchesSinceEpic = 0
    app.hatchesSinceLegendary = 0

    app.baseX = 250
    app.baseY = 450
    app.enemyBaseX = 1650
    app.enemyBaseY = 1400
    app.enemyEggs = 100

    app.chests = [
        [650, 250, False],
        [1250, 250, False],
        [1750, 650, False],
        [650, 1250, False],
        [1200, 1000, False],
        [1750, 1750, False],
        [400, 1700, False],
        [1000, 1800, False]
    ]
    app.chestsOpened = 0

    app.questEggs = 0
    app.questChestGoal = 3
    app.questBossDone = False

    app.npcs = [
        [450, 450, 'FARMER'],
        [1100, 300, 'EXPLORER'],
        [1450, 1650, 'GUARDIAN']
    ]

    app.bossX = 1000
    app.bossY = 1000
    app.bossHealth = 5
    app.bossDefeated = False
    app.bossReward = False
    app.bossCooldown = 0

    # World progression: World 2 unlocks when the World 1 boss is defeated.
    app.currentWorld = 1
    app.world2Unlocked = False
    app.world2BossDefeated = False
    app.world2BossHealth = 8

    app.shopOpen = False
    app.showControls = True
    app.showHUD = True

    app.message = 'Explore the world and find eggs!'
    app.gameOver = False
    app.reachedEggMilestone = False
    app.tick = 0
    app.stepsPerSecond = 30


def distance(x1, y1, x2, y2):
    return ((x1-x2)**2 + (y1-y2)**2)**0.5


def drawOvalBox(left, top, width, height, **kwargs):
    # CMU CS Academy drawOval uses its center point, while these game
    # coordinates are written as the top-left corner of an oval.
    drawOval(left + width/2, top + height/2, width, height, **kwargs)


# PLAYER


def drawPlayer(app, x, y):
    # Polished block-style adventurer with layered shading.
    drawOval(x, y+17, 38, 12, fill='black', opacity=28)
    drawOval(x, y+14, 27, 7, fill='darkSlateGray', opacity=45)

    # Backpack and arms.
    drawRect(x-15, y-2, 8, 19, fill='saddleBrown',
             border='black', borderWidth=1)
    drawRect(x-18, y+1, 7, 13, fill='peru')
    drawLine(x-10, y+1, x-18, y+13, fill='royalBlue', lineWidth=7)
    drawLine(x+10, y+1, x+18, y+13, fill='royalBlue', lineWidth=7)
    drawCircle(x-18, y+14, 4, fill='peachPuff')
    drawCircle(x+18, y+14, 4, fill='peachPuff')

    # Legs and boots.
    drawLine(x-6, y+13, x-7, y+25, fill='navy', lineWidth=7)
    drawLine(x+6, y+13, x+7, y+25, fill='navy', lineWidth=7)
    drawOval(x-8, y+26, 13, 6, fill='darkSlateGray')
    drawOval(x+8, y+26, 13, 6, fill='darkSlateGray')

    # Jacket with highlights.
    drawPolygon(x-12, y-5, x+12, y-5, x+15, y+15,
                x-15, y+15, fill='royalBlue',
                border='midnightBlue', borderWidth=2)
    drawPolygon(x-12, y-5, x-5, y-5, x-5, y+14,
                x-15, y+14, fill='blue')
    drawLine(x, y-3, x, y+13, fill='lightBlue', lineWidth=2)
    drawCircle(x, y+2, 2, fill='gold')
    drawCircle(x, y+9, 2, fill='gold')

    # Head, hair and face.
    drawCircle(x, y-17, 12, fill='peachPuff',
               border='saddleBrown', borderWidth=1)
    drawOval(x, y-26, 23, 10, fill='saddleBrown')
    drawOval(x-8, y-22, 8, 12, fill='saddleBrown')
    drawCircle(x-4, y-17, 1.8, fill='black')
    drawCircle(x+4, y-17, 1.8, fill='black')
    drawLine(x-3, y-11, x+3, y-11, fill='darkRed', lineWidth=1)

    # Equipped cosmetic.
    hat = app.equippedHat
    if hat == 'Santa Hat':
        drawOval(x, y-27, 27, 7, fill='white', border='lightGray')
        drawPolygon(x-11, y-27, x+11, y-27, x+5, y-48,
                    x-7, y-43, fill='crimson', border='darkRed')
        drawCircle(x-7, y-43, 4, fill='white')
        drawCircle(x+5, y-48, 5, fill='white')
    elif hat == 'Elf Hat':
        drawPolygon(x-12, y-25, x+12, y-25, x+4, y-48,
                    x-8, y-39, fill='forestGreen', border='darkGreen')
        drawCircle(x+4, y-48, 4, fill='gold')
    elif hat == 'Reindeer Antlers':
        for side in [-1, 1]:
            drawLine(x+side*7, y-24, x+side*12, y-39,
                     fill='saddleBrown', lineWidth=4)
            drawLine(x+side*12, y-39, x+side*19, y-44,
                     fill='saddleBrown', lineWidth=3)
            drawLine(x+side*12, y-39, x+side*10, y-48,
                     fill='saddleBrown', lineWidth=3)
        drawCircle(x, y-26, 5, fill='crimson')
    elif hat == 'Snowman Hat':
        drawRect(x-12, y-42, 24, 16, fill='black')
        drawRect(x-17, y-28, 34, 5, fill='black')
        drawRect(x-12, y-33, 24, 4, fill='crimson')
    elif hat in ['Golden Crown', 'Frost Crown']:
        crownColor = 'gold' if hat == 'Golden Crown' else 'cyan'
        drawPolygon(x-14, y-26, x-12, y-40, x-4, y-31,
                    x, y-46, x+5, y-31, x+13, y-40,
                    x+14, y-26, fill=crownColor,
                    border='darkOrange' if hat == 'Golden Crown' else 'blue')
    drawLabel('PLAYER', x, y+36, size=9, bold=True, fill='white')


def spawnSecretEgg(app):
    if app.arloFound or app.secretEgg is not None:
        return

    corners = [
        (250, 150), (1750, 150),
        (250, 1850), (1750, 1850)
    ]

    app.secretEgg = random.choice(corners)
    app.message = 'A SECRET APPLE HAS APPEARED!'


def drawSecretEgg(app, camX, camY):
    if app.secretEgg is None:
        return

    x = app.secretEgg[0] - camX
    y = app.secretEgg[1] - camY

    drawCircle(x, y, 43, fill='purple')
    drawCircle(x, y, 34, fill='gold')
    drawOval(x-22, y-20, 44, 48,
             fill='crimson', border='gold',
             borderWidth=4)

    drawCircle(x-10, y-8, 8, fill='red')
    drawCircle(x+10, y-8, 8, fill='red')

    drawLine(x, y-18, x+3, y-34,
             fill='saddleBrown', lineWidth=5)

    drawOval(x+2, y-39, 22, 11,
             fill='limeGreen', rotateAngle=-30)

    drawCircle(x-32, y-25, 4, fill='white')
    drawCircle(x+32, y-25, 4, fill='gold')

    drawLabel('SECRET GOD', x, y-58,
              size=14, bold=True, fill='purple')
    drawLabel("ARLO'S SON", x, y+43,
              size=13, bold=True, fill='gold')
    drawLabel('PRESS E', x, y+62,
              size=11, bold=True)


def spawnEliEgg(app):
    # ELI only appears in World 2 and can only be collected once.
    if app.currentWorld != 2 or app.eliFound or app.eliEgg is not None:
        return

    corners = [
        (180, 180), (1820, 180),
        (180, 1820), (1820, 1820),
        (1000, 250), (1000, 1750)
    ]
    app.eliEgg = random.choice(corners)
    app.message = 'A SECOND SECRET GOD HAS APPEARED IN WORLD 2!'


def drawEliEgg(app, camX, camY):
    if app.currentWorld != 2 or app.eliEgg is None:
        return

    x = app.eliEgg[0] - camX
    y = app.eliEgg[1] - camY

    # Bright cosmic egg with a distinctive ELI label.
    drawCircle(x, y, 46, fill='deepSkyBlue', opacity=35)
    drawCircle(x, y, 36, fill='gold', border='white', borderWidth=3)
    drawOvalBox(x-22, y-28, 44, 56, fill='royalBlue',
                border='cyan', borderWidth=3)
    drawOvalBox(x-13, y-18, 10, 18, fill='lightCyan',
                rotateAngle=-25)
    drawCircle(x-9, y-5, 5, fill='white')
    drawCircle(x+9, y-5, 5, fill='white')
    drawCircle(x-9, y-5, 2, fill='black')
    drawCircle(x+9, y-5, 2, fill='black')
    drawLabel('SECRET GOD', x, y-62, size=14,
              bold=True, fill='cyan')
    drawLabel('ELI', x, y+42, size=17,
              bold=True, fill='gold')
    drawLabel('PRESS E', x, y+64, size=11,
              bold=True, fill='white')


# WORLD EGGS

def drawWorldEggs(app, camX, camY):
    for egg in app.worldEggs:
        x = egg[0] - camX
        y = egg[1] - camY

        drawOvalBox(x-11, y+8, 22, 7, fill='gray',
                    opacity=35)
        if app.currentWorld in (2, 3):
            eggStyle = (int(egg[0] + egg[1]) // 70) % 3
            eggInfo = (app.world2EggTypes if app.currentWorld == 2
                       else app.world3EggTypes)[eggStyle]
            drawOvalBox(x-9, y-12, 18, 24,
                        fill=eggInfo[1], border=eggInfo[2],
                        borderWidth=2)
            drawCircle(x-3, y-5, 3, fill='white')
            drawCircle(x+4, y+3, 2, fill='gold')
        else:
            drawOvalBox(x-9, y-12, 18, 24,
                        fill='gainsboro', border='gray',
                        borderWidth=2)
            drawOvalBox(x-7, y-12, 13, 20,
                        fill='white')
            drawOvalBox(x-5, y-7, 5, 8,
                        fill='lightBlue')


# FARM


def drawFarm(app, camX, camY):
    fx, fy = app.farmX-camX, app.farmY-camY
    drawOval(fx, fy+83, 240, 35, fill='black', opacity=25)
    drawRect(fx-112, fy-82, 224, 164, fill='sienna',
             border='saddleBrown', borderWidth=5)
    drawRect(fx-103, fy-73, 206, 146, fill='burlyWood',
             border='peru', borderWidth=3)
    # Wooden plank floor.
    for yy in [-48, -12, 24, 60]:
        drawLine(fx-98, fy+yy, fx+98, fy+yy,
                 fill='peru', lineWidth=2)
    for xx in [-65, 0, 65]:
        drawLine(fx+xx, fy-68, fx+xx, fy+68,
                 fill='peru', lineWidth=1)
    drawRect(fx-116, fy-94, 232, 18, fill='darkGreen',
             border='black', borderWidth=2)
    drawLabel('EGG FARM', fx, fy-85, size=13,
              bold=True, fill='white')
    drawLabel('E  PLACE / HATCH', fx, fy+99,
              size=10, bold=True, fill='darkGreen')
    for sx, sy in app.farmSlots:
        x, y = sx-camX, sy-camY
        drawOval(x, y+8, 38, 13, fill='black', opacity=20)
        drawOval(x, y, 32, 25, fill='darkOliveGreen',
                 border='saddleBrown', borderWidth=2)
        drawOval(x, y-3, 23, 16, fill='peru')
    for egg in app.farmEggs:
        x, y = egg[0]-camX, egg[1]-camY
        eggType = egg[3] if len(egg) > 3 else 0
        if app.currentWorld == 2:
            info = app.world2EggTypes[eggType]
        elif app.currentWorld == 3:
            info = app.world3EggTypes[eggType]
        else:
            info = ['EGG', 'white', 'gray']
        drawOval(x, y+10, 34, 10, fill='black', opacity=25)
        drawOval(x, y, 24, 32, fill=info[1],
                 border='gold' if egg[2] >= app.hatchTime else info[2],
                 borderWidth=3 if egg[2] >= app.hatchTime else 2)
        drawOval(x-5, y-7, 6, 12, fill='white', opacity=75)
        drawCircle(x+5, y+4, 2, fill='white')
        if egg[2] >= app.hatchTime:
            drawCircle(x, y-24, 4, fill='gold')
            drawLabel('READY!', x, y-35, size=9,
                      bold=True, fill='darkGreen')
        else:
            remaining = (app.hatchTime-egg[2]+29)//30
            drawLabel(str(remaining)+'s', x, y-25,
                      size=9, bold=True, fill='white')



def drawChests(app, camX, camY):
    for chest in app.chests:
        x, y = chest[0]-camX, chest[1]-camY
        drawOval(x, y+13, 38, 10, fill='black', opacity=25)
        if chest[2]:
            drawRect(x-15, y-8, 30, 18, fill='gray',
                     border='darkSlateGray', borderWidth=2)
            drawLabel('EMPTY', x, y-22, size=7, bold=True)
        else:
            drawCircle(x, y-4, 23, fill='gold', opacity=18)
            drawRect(x-17, y-10, 34, 21, fill='saddleBrown',
                     border='black', borderWidth=2)
            drawRect(x-19, y-14, 38, 10, fill='peru',
                     border='black', borderWidth=2)
            drawRect(x-17, y-4, 34, 5, fill='gold')
            drawRect(x-3, y-12, 6, 18, fill='gold',
                     border='darkGoldenrod')
            drawCircle(x, y-3, 3, fill='white')
            drawLabel('CHEST', x, y-27, size=8,
                      bold=True, fill='gold')



def drawNPCs(app, camX, camY):
    npcColors = {'FARMER':'forestGreen', 'EXPLORER':'royalBlue',
                 'GUARDIAN':'darkViolet'}
    for npc in app.npcs:
        x, y = npc[0]-camX, npc[1]-camY
        drawOval(x, y+19, 32, 9, fill='black', opacity=25)
        drawLine(x-7, y+8, x-9, y+22, fill='saddleBrown', lineWidth=5)
        drawLine(x+7, y+8, x+9, y+22, fill='saddleBrown', lineWidth=5)
        drawPolygon(x-10, y-5, x+10, y-5, x+13, y+12,
                    x-13, y+12, fill=npcColors.get(npc[2], 'gray'),
                    border='black', borderWidth=1)
        drawCircle(x, y-17, 10, fill='peachPuff', border='sienna')
        drawOval(x, y-25, 21, 7, fill='saddleBrown')
        drawCircle(x-3, y-17, 1.5, fill='black')
        drawCircle(x+3, y-17, 1.5, fill='black')
        drawRect(x-24, y-45, 48, 13, fill='white',
                 border='gray', borderWidth=1)
        drawLabel(npc[2], x, y-38, size=7, bold=True,
                  fill='darkSlateGray')
        drawLabel('E', x, y+31, size=9, bold=True, fill='gold')



def drawBoss(app, camX, camY):
    x, y = app.bossX-camX, app.bossY-camY
    if app.bossDefeated:
        drawCircle(x, y, 30, fill='gold', opacity=18)
        drawLabel('BOSS DEFEATED!', x, y-48, size=12,
                  bold=True, fill='gold')
        return
    drawCircle(x, y, 54, fill='red' if app.currentWorld == 1 else
               ('purple' if app.currentWorld == 2 else 'cyan'), opacity=18)
    drawOval(x, y+25, 90, 22, fill='black', opacity=30)
    if app.currentWorld == 3:
        # Snow guardian with crown, scarf and icy armor.
        drawPolygon(x-37, y+18, x-30, y-25, x-18, y-39,
                    x, y-30, x+18, y-39, x+30, y-25,
                    x+37, y+18, fill='aliceBlue',
                    border='lightBlue', borderWidth=4)
        drawCircle(x, y-18, 27, fill='white',
                   border='lightBlue', borderWidth=4)
        drawPolygon(x-23, y-35, x-17, y-53, x-6, y-39,
                    x, y-58, x+8, y-39, x+19, y-53,
                    x+24, y-34, fill='crimson', border='gold')
        drawCircle(x-9, y-19, 5, fill='black')
        drawCircle(x+9, y-19, 5, fill='black')
        drawLine(x-11, y-3, x+11, y-3, fill='crimson', lineWidth=5)
        bossTitle = 'SANTA GUARDIAN'
        health = app.world3BossHealth
    elif app.currentWorld == 2:
        drawCircle(x, y, 36, fill='darkSlateBlue',
                   border='cyan', borderWidth=5)
        drawPolygon(x-27, y-20, x-47, y-48, x-12, y-33,
                    x, y-57, x+14, y-32, x+45, y-48,
                    x+27, y-15, fill='mediumPurple', border='cyan')
        drawCircle(x-12, y-5, 7, fill='cyan')
        drawCircle(x+12, y-5, 7, fill='cyan')
        drawCircle(x-12, y-5, 3, fill='white')
        drawCircle(x+12, y-5, 3, fill='white')
        bossTitle = 'WORLD 2 TITAN'
        health = 8
    else:
        drawCircle(x, y, 35, fill='purple',
                   border='darkMagenta', borderWidth=5)
        drawPolygon(x-27, y-20, x-39, y-47, x-9, y-34,
                    x, y-53, x+11, y-34, x+39, y-47,
                    x+27, y-20, fill='darkViolet', border='black')
        drawCircle(x-12, y-7, 7, fill='red')
        drawCircle(x+12, y-7, 7, fill='red')
        drawOval(x, y+12, 20, 8, fill='black')
        bossTitle = 'WORLD 1 BOSS'
        health = 5
    drawLabel(bossTitle, x, y-68, size=13,
              bold=True, fill='gold')
    drawRect(x-35, y+43, 70, 10, fill='darkRed',
             border='black', borderWidth=1)
    drawRect(x-33, y+45, 66*max(0, app.bossHealth)/health, 6,
             fill='limeGreen')
    drawLabel(str(max(0, app.bossHealth))+' / '+str(health),
              x, y+62, size=8, bold=True, fill='white')
    drawLabel('PRESS G', x, y+77, size=9, bold=True, fill='gold')



def drawBiomes(app, camX, camY):
    if app.currentWorld == 2:
        drawRect(-camX, -camY, 2000, 2000, fill='midnightBlue')
        drawRect(-camX, 0-camY, 2000, 700, fill='darkSlateBlue')
        drawRect(-camX, 700-camY, 2000, 600, fill='darkMagenta')
        drawRect(-camX, 1300-camY, 2000, 700, fill='darkSlateGray')
        drawLabel('STARFALL REALM', 1000-camX, 95-camY,
                  size=25, bold=True, fill='white')
        for sx in range(80, 1950, 115):
            for sy in range(100, 1950, 145):
                if (sx*3+sy*7) % 5 == 0:
                    drawCircle(sx-camX, sy-camY, 2,
                               fill='lightCyan', opacity=70)
        for x in range(130, 1950, 260):
            for y in range(180, 1900, 310):
                if abs(x-1000) < 260 and abs(y-1000) < 220:
                    continue
                drawPolygon(x-camX, y-camY-37,
                            x-camX-22, y-camY+17,
                            x-camX+22, y-camY+17,
                            fill='darkViolet', border='cyan', borderWidth=2)
                drawPolygon(x-camX, y-camY-25,
                            x-camX-8, y-camY+12,
                            x-camX+8, y-camY+12,
                            fill='lightCyan')
        drawLabel('NEBULA PLAINS', 450-camX, 300-camY,
                  size=17, bold=True, fill='plum')
        drawLabel('SHADOW LANDS', 450-camX, 1500-camY,
                  size=17, bold=True, fill='lightBlue')
        drawLabel('CRYSTAL WASTES', 1550-camX, 1500-camY,
                  size=17, bold=True, fill='cyan')
        return

    if app.currentWorld == 3:
        drawRect(-camX, -camY, 2000, 2000, fill='snow')
        drawRect(-camX, 760-camY, 2000, 100, fill='lightBlue')
        drawRect(-camX, 790-camY, 2000, 28, fill='white')
        drawLabel('CHRISTMAS WONDERLAND', 1000-camX, 95-camY,
                  size=25, bold=True, fill='crimson')
        drawLabel('NORTH POLE VILLAGE', 450-camX, 300-camY,
                  size=17, bold=True, fill='darkGreen')
        drawLabel('FROSTY FOREST', 450-camX, 1500-camY,
                  size=17, bold=True, fill='blue')
        drawLabel('CANDY CANE CANYON', 1550-camX, 1500-camY,
                  size=17, bold=True, fill='crimson')
        for gx, gy in [(350,350),(550,400),(1450,350),
                       (1650,500),(350,1550),(1650,1650)]:
            x, y = gx-camX, gy-camY
            drawRect(x-14, y-10, 28, 21, fill='crimson',
                     border='darkRed', borderWidth=2)
            drawRect(x-3, y-10, 6, 21, fill='gold')
            drawRect(x-14, y-3, 28, 6, fill='gold')
            drawCircle(x, y-12, 5, fill='gold')
        for sx in range(50, 2000, 95):
            for sy in range(70, 2000, 115):
                if (sx*5+sy*3) % 7 == 0:
                    drawCircle(sx-camX, sy-camY, 2,
                               fill='white', border='lightBlue')
        return

    # World 1 has distinct desert, snow forest and crystal biomes.
    drawRect(-camX, -camY, 2000, 2000, fill='paleGreen')
    drawRect(1200-camX, -camY, 800, 800, fill='wheat')
    drawRect(-camX, 1100-camY, 800, 900, fill='lightCyan')
    drawRect(1200-camX, 1100-camY, 800, 900, fill='lavender')
    # Subtle terrain speckles, fixed to world coordinates.
    for sx in range(35, 2000, 80):
        for sy in range(35, 2000, 90):
            if (sx*11+sy*3) % 4 == 0:
                if sx >= 1200 and sy < 800:
                    dot = 'tan'
                elif sx < 800 and sy >= 1100:
                    dot = 'white'
                elif sx >= 1200 and sy >= 1100:
                    dot = 'thistle'
                else:
                    dot = 'lightGreen'
                drawCircle(sx-camX, sy-camY, 2, fill=dot, opacity=55)
    drawLabel('DESERT', 1600-camX, 100-camY,
              size=21, bold=True, fill='saddleBrown')
    drawLabel('SNOW FOREST', 400-camX, 1180-camY,
              size=21, bold=True, fill='blue')
    drawLabel('CRYSTAL VALLEY', 1600-camX, 1180-camY,
              size=21, bold=True, fill='purple')
    for x in range(1300, 1950, 180):
        drawRect(x-camX-5, 350-camY, 10, 35, fill='saddleBrown')
        drawOval(x-camX, 325-camY, 52, 38, fill='darkGreen')
    for x in range(100, 750, 160):
        for y in range(1300, 1950, 180):
            drawLine(x-camX, y-camY, x-camX, y+25-camY,
                     fill='saddleBrown', lineWidth=6)
            drawCircle(x-camX, y-8-camY, 20,
                       fill='white', border='lightBlue')
    for x in range(1300, 1950, 150):
        for y in range(1300, 1950, 170):
            drawPolygon(x-camX, y-camY-25,
                        x-camX-17, y-camY+15,
                        x-camX+17, y-camY+15,
                        fill='cyan', border='blue')



def drawWorld(app, camX, camY):
    drawRect(0, 0, 600, 400,
             fill='midnightBlue' if app.currentWorld == 2 else
             ('aliceBlue' if app.currentWorld == 3 else 'paleGreen'))
    drawBiomes(app, camX, camY)

    # Main roads: dark edging, warm center, and dashed markings.
    roadColor = 'slateGray' if app.currentWorld == 2 else (
        'lightSteelBlue' if app.currentWorld == 3 else 'peru')
    roadEdge = 'darkSlateGray' if app.currentWorld != 3 else 'white'
    for y in [800]:
        drawLine(-camX, y-camY, 2000-camX, y-camY,
                 fill=roadEdge, lineWidth=76)
        drawLine(-camX, y-camY, 2000-camX, y-camY,
                 fill=roadColor, lineWidth=62)
        for xx in range(30, 2000, 100):
            drawLine(xx-camX, y-camY, xx+42-camX, y-camY,
                     fill='white', lineWidth=3)
    drawLine(1000-camX, -camY, 1000-camX, 2000-camY,
             fill=roadEdge, lineWidth=76)
    drawLine(1000-camX, -camY, 1000-camX, 2000-camY,
             fill=roadColor, lineWidth=62)
    for yy in range(30, 2000, 100):
        drawLine(1000-camX, yy-camY, 1000-camX, yy+42-camY,
                 fill='white', lineWidth=3)
    drawLine(250-camX, 450-camY, 250-camX, 600-camY,
             fill='sienna' if app.currentWorld == 1 else 'lightSteelBlue',
             lineWidth=32)

    # Lake and shoreline.
    lakeFill = 'lightBlue' if app.currentWorld == 1 else (
        'darkViolet' if app.currentWorld == 2 else 'aliceBlue')
    lakeEdge = 'blue' if app.currentWorld == 1 else (
        'cyan' if app.currentWorld == 2 else 'lightBlue')
    drawOval(1000-camX, 1000-camY, 455, 335,
             fill='darkSlateGray', opacity=18)
    drawOval(1000-camX, 1000-camY, 435, 315,
             fill='sandyBrown' if app.currentWorld == 1 else lakeEdge,
             border=lakeEdge, borderWidth=5)
    drawOval(1000-camX, 1000-camY, 405, 285,
             fill=lakeFill, border='white', borderWidth=2)
    for dx, dy in [(-95,-45),(-25,35),(75,-55),(110,50)]:
        drawLine(1000+dx-camX, 1000+dy-camY,
                 1030+dx-camX, 990+dy-camY,
                 fill='white', opacity=65, lineWidth=3)

    # Trees are placed on a regular world grid, avoiding paths and landmarks.
    for tx in range(100, 1900, 220):
        for ty in range(100, 1900, 220):
            if abs(ty-800) < 85 or abs(tx-1000) < 85:
                continue
            if abs(tx-250) < 150 and abs(ty-450) < 130:
                continue
            if abs(tx-1650) < 160 and abs(ty-1400) < 130:
                continue
            if abs(tx-1000) < 250 and abs(ty-1000) < 180:
                continue
            if abs(tx-250) < 155 and abs(ty-600) < 135:
                continue
            if tx >= 1200 and ty < 800 or tx < 800 and ty >= 1100:
                continue
            if tx >= 1200 and ty >= 1100:
                continue
            x, y = tx-camX, ty-camY
            drawOval(x, y+21, 53, 14, fill='black', opacity=23)
            if app.currentWorld == 3:
                drawRect(x-5, y-2, 10, 29, fill='saddleBrown')
                drawPolygon(x, y-65, x-34, y-9, x+34, y-9,
                            fill='darkGreen', border='forestGreen', borderWidth=2)
                drawPolygon(x, y-43, x-28, y+7, x+28, y+7,
                            fill='forestGreen', border='darkGreen', borderWidth=2)
                drawPolygon(x, y-24, x-20, y+17, x+20, y+17,
                            fill='green')
                drawCircle(x-13, y-22, 4, fill='crimson')
                drawCircle(x+13, y-34, 4, fill='gold')
                drawCircle(x, y-49, 4, fill='cyan')
                drawPolygon(x-5, y-62, x+5, y-62, x, y-73, fill='gold')
                drawCircle(x-20, y+7, 4, fill='white')
            elif app.currentWorld == 2:
                drawPolygon(x-7, y+22, x-5, y-22, x+6, y-22,
                            x+9, y+22, fill='darkSlateBlue',
                            border='cyan', borderWidth=2)
                drawPolygon(x, y-76, x-34, y-12, x+34, y-12,
                            fill='darkViolet', border='cyan', borderWidth=3)
                drawPolygon(x, y-60, x-23, y-8, x+23, y-8,
                            fill='royalBlue', border='lightCyan', borderWidth=2)
                drawCircle(x, y-38, 5, fill='white')
                drawCircle(x-13, y-24, 3, fill='cyan')
                drawCircle(x+14, y-28, 3, fill='plum')
            else:
                drawRect(x-6, y-2, 12, 31, fill='saddleBrown',
                         border='sienna', borderWidth=1)
                drawOval(x, y-25, 54, 45, fill='darkGreen',
                         border='forestGreen', borderWidth=2)
                drawOval(x-8, y-40, 42, 39, fill='forestGreen',
                         border='darkGreen', borderWidth=2)
                drawOval(x+3, y-30, 30, 28, fill='green')
                drawCircle(x-12, y-34, 5, fill='limeGreen')
                drawCircle(x+12, y-20, 5, fill='limeGreen')
                drawCircle(x-2, y-48, 4, fill='paleGreen')

    # Landmarks and interactables.
    drawFarm(app, camX, camY)
    drawWorldEggs(app, camX, camY)
    drawSecretEgg(app, camX, camY)
    drawEliEgg(app, camX, camY)
    drawEganBurger(app, camX, camY)
    drawGarretCage(app, camX, camY)
    drawChests(app, camX, camY)
    drawNPCs(app, camX, camY)
    drawBoss(app, camX, camY)
    drawLabel('LAKE' if app.currentWorld == 1 else
              ('VOID POOL' if app.currentWorld == 2 else 'FROZEN LAKE'),
              1000-camX, 1000-camY, size=16, bold=True,
              fill='darkBlue' if app.currentWorld != 2 else 'white')

    # Home base designs.
    bx, by = app.baseX-camX, app.baseY-camY
    if app.currentWorld == 3:
        drawOval(bx, by+50, 150, 25, fill='black', opacity=25)
        drawRect(bx-62, by-35, 124, 80, fill='crimson',
                 border='darkRed', borderWidth=4)
        drawPolygon(bx-70, by-35, bx, by-85, bx+70, by-35,
                    fill='forestGreen', border='gold', borderWidth=3)
        drawRect(bx-13, by+5, 26, 40, fill='saddleBrown', border='gold')
        for wx in [-37, 37]:
            drawRect(bx+wx-10, by-20, 20, 22, fill='lightBlue',
                     border='white', borderWidth=2)
        drawLabel("SANTA'S WORKSHOP", bx, by-94,
                  size=12, bold=True, fill='crimson')
    elif app.currentWorld == 2:
        drawOval(bx, by+55, 155, 25, fill='black', opacity=25)
        drawPolygon(bx-72, by+42, bx+72, by+42,
                    bx+85, by+58, bx-58, by+58,
                    fill='midnightBlue', border='cyan', borderWidth=3)
        drawRect(bx-58, by-35, 116, 78, fill='darkSlateBlue',
                 border='cyan', borderWidth=3)
        drawPolygon(bx-58, by-35, bx, by-72, bx+58, by-35,
                    fill='indigo', border='plum', borderWidth=3)
        drawPolygon(bx-13, by+42, bx-13, by-7, bx, by-25,
                    bx+13, by-7, bx+13, by+42,
                    fill='darkViolet', border='lightCyan', borderWidth=2)
        drawCircle(bx, by-43, 9, fill='cyan', border='white', borderWidth=2)
        drawLabel('STARFALL BASE', bx, by-82,
                  size=13, bold=True, fill='cyan')
    else:
        drawOval(bx, by+52, 145, 24, fill='black', opacity=25)
        drawRect(bx-58, by-39, 116, 82, fill='sandyBrown',
                 border='saddleBrown', borderWidth=4)
        drawPolygon(bx-68, by-38, bx, by-83, bx+68, by-38,
                    fill='fireBrick', border='saddleBrown', borderWidth=3)
        drawRect(bx-14, by+3, 28, 40, fill='saddleBrown', border='black')
        for wx in [-35, 35]:
            drawRect(bx+wx-9, by-20, 18, 20, fill='lightBlue',
                     border='white', borderWidth=2)
        drawLabel('YOUR BASE', bx, by-91, size=13,
                  bold=True, fill='darkGreen')
    drawLabel('EGGS: '+str(app.eggs), bx, by+20,
              size=10, bold=True, fill='white')

    # Enemy base.
    ex, ey = app.enemyBaseX-camX, app.enemyBaseY-camY
    drawOval(ex, ey+55, 160, 25, fill='black', opacity=25)
    drawRect(ex-65, ey-42, 130, 90, fill='fireBrick',
             border='darkRed', borderWidth=4)
    drawPolygon(ex-74, ey-40, ex, ey-88, ex+74, ey-40,
                fill='darkRed', border='black', borderWidth=3)
    drawRect(ex-15, ey+5, 30, 43, fill='saddleBrown', border='black')
    drawLabel('ENEMY BASE', ex, ey-20, size=12,
              bold=True, fill='white')
    drawLabel('EGGS: '+str(app.enemyEggs), ex, ey+25,
              size=10, bold=True, fill='gold')

    # Portal with layered rings.
    portalX, portalY = 370-camX, 450-camY
    if app.currentWorld == 1 and app.world2Unlocked:
        pColor, pBorder, pText = 'purple', 'cyan', 'WORLD 2'
    elif app.currentWorld == 2 and app.world3Unlocked:
        pColor, pBorder, pText = 'crimson', 'gold', 'WORLD 3'
    elif app.currentWorld == 2:
        pColor, pBorder, pText = 'purple', 'cyan', 'WORLD 1'
    elif app.currentWorld == 3:
        pColor, pBorder, pText = 'lightBlue', 'white', 'WORLD 1'
    else:
        pColor, pBorder, pText = None, None, ''
    if pColor is not None:
        drawOval(portalX, portalY, 75, 91, fill=pColor,
                 border=pBorder, borderWidth=5)
        drawOval(portalX, portalY, 53, 72, fill='midnightBlue',
                 border='white', borderWidth=2)
        drawOval(portalX, portalY, 28, 54, fill='royalBlue',
                 opacity=70)
        drawCircle(portalX-12, portalY-15, 3, fill='white')
        drawCircle(portalX+13, portalY+12, 3, fill='cyan')
        drawLabel(pText, portalX, portalY-59,
                  size=9, bold=True, fill='white')
        drawLabel('PRESS E', portalX, portalY+59,
                  size=9, bold=True, fill='white')

    drawRect(-camX, -camY, app.worldWidth, app.worldHeight,
             fill=None, border='darkSlateGray', borderWidth=8)


def drawPetSkin(pet, x, y):
    name = pet[0]
    rarity = pet[1]
    color = pet[3]

    drawOvalBox(x-14, y+10, 28, 7, fill='darkGray')
    drawOvalBox(x-10, y+6, 8, 5, fill='saddleBrown',
             border='black')
    drawOvalBox(x+2, y+6, 8, 5, fill='saddleBrown',
             border='black')

    if name in ['Phoenix', 'Star Phoenix',
                'Thunder Bird', 'Dragon',
                'Crystal Dragon', 'Galaxy Dragon',
                'Griffin', 'Golden Griffin']:

        wingColor = 'gold'
        if name in ['Crystal Dragon', 'Galaxy Dragon']:
            wingColor = 'cyan'
        elif name in ['Phoenix', 'Star Phoenix']:
            wingColor = 'orange'

        drawOvalBox(x-20, y-8, 14, 15,
                 fill=wingColor, border='black',
                 rotateAngle=-25)
        drawOvalBox(x+6, y-8, 14, 15,
                 fill=wingColor, border='black',
                 rotateAngle=25)

    if rarity == 'Mythical':
        drawCircle(x, y, 16, fill=None,
                   border='gold', borderWidth=2)

    if name in ['Fox', 'Red Panda', 'Kitsune',
                'Cosmic Kitsune', 'Celestial Fox']:
        drawOvalBox(x-20, y+1, 16, 9,
                 fill=color, border='black',
                 rotateAngle=-30)
        drawCircle(x-24, y-1, 4, fill='white')

    elif name in ['Raccoon', 'Squirrel']:
        drawOvalBox(x-20, y+2, 17, 8,
                 fill='saddleBrown',
                 border='black', rotateAngle=-25)
        drawLine(x-22, y-1, x-17, y+4,
                 fill='black', lineWidth=2)

    elif name in ['Dragon', 'Crystal Dragon',
                  'Galaxy Dragon', 'Void Serpent']:
        drawPolygon(x-9, y+7,
                    x-23, y+14,
                    x-15, y+1,
                    fill=color, border='black')

    drawOvalBox(x-12, y-10, 24, 21,
             fill=color, border='black')
    drawOvalBox(x-7, y+1, 14, 8,
             fill='ivory', border='darkGray')
    drawOvalBox(x-7, y-9, 5, 3,
             fill='white', rotateAngle=-20)

    if name in ['Chick', 'Duckling']:
        drawPolygon(x-8, y-7,
                    x-12, y-19,
                    x-2, y-11,
                    fill=color, border='black')
        drawPolygon(x+8, y-7,
                    x+12, y-19,
                    x+2, y-11,
                    fill=color, border='black')

    elif name in ['Brown Bunny', 'Fox', 'Kitten',
                  'Puppy', 'Mouse', 'Red Panda',
                  'Raccoon', 'Frost Wolf',
                  'Kitsune', 'Shadow Panther',
                  'Celestial Fox', 'Cosmic Kitsune']:

        drawOvalBox(x-10, y-21, 7, 15,
                 fill=color, border='black',
                 rotateAngle=-15)
        drawOvalBox(x+3, y-21, 7, 15,
                 fill=color, border='black',
                 rotateAngle=15)

        if name == 'Brown Bunny':
            drawOvalBox(x-8, y-19, 3, 10, fill='pink')
            drawOvalBox(x+5, y-19, 3, 10, fill='pink')

    elif name == 'Lamb':
        drawCircle(x-9, y-11, 5, fill='white')
        drawCircle(x+9, y-11, 5, fill='white')

    elif name == 'Panda':
        drawCircle(x-8, y-14, 5, fill='black')
        drawCircle(x+8, y-14, 5, fill='black')

    elif name == 'Koala':
        drawCircle(x-11, y-13, 6, fill='gray')
        drawCircle(x+11, y-13, 6, fill='gray')
        drawCircle(x-11, y-13, 3, fill='pink')
        drawCircle(x+11, y-13, 3, fill='pink')

    elif name == 'Owl':
        drawPolygon(x-9, y-10,
                    x-13, y-22,
                    x-2, y-15,
                    fill=color, border='black')
        drawPolygon(x+9, y-10,
                    x+13, y-22,
                    x+2, y-15,
                    fill=color, border='black')

    if name == 'Turtle':
        drawOvalBox(x-10, y-7, 20, 15,
                 fill='darkGreen', border='black')
        drawLine(x, y-7, x, y+7,
                 fill='limeGreen', lineWidth=2)
        drawLine(x-8, y, x+8, y,
                 fill='limeGreen', lineWidth=2)

    if name == 'Hedgehog':
        for i in range(5):
            drawLine(x-9+i*4, y-7,
                     x-12+i*4, y-17,
                     fill='saddleBrown', lineWidth=3)

    if name == 'Penguin':
        drawOvalBox(x-7, y-3, 14, 13, fill='white')
        drawPolygon(x-4, y+1,
                    x+4, y+1,
                    x, y+7, fill='orange')

    if name == 'Frog':
        drawCircle(x-6, y-12, 5, fill='limeGreen')
        drawCircle(x+6, y-12, 5, fill='limeGreen')
        drawCircle(x-6, y-12, 2, fill='black')
        drawCircle(x+6, y-12, 2, fill='black')

    if name in ['Deer', 'Crystal Deer']:
        drawLine(x-6, y-13, x-11, y-24,
                 fill='saddleBrown', lineWidth=2)
        drawLine(x-11, y-20, x-16, y-24,
                 fill='saddleBrown', lineWidth=2)
        drawLine(x+6, y-13, x+11, y-24,
                 fill='saddleBrown', lineWidth=2)
        drawLine(x+11, y-20, x+16, y-24,
                 fill='saddleBrown', lineWidth=2)

    if name == 'Axolotl':
        for side in [-1, 1]:
            drawLine(x+side*9, y-5,
                     x+side*17, y-13,
                     fill='hotPink', lineWidth=3)
            drawLine(x+side*10, y,
                     x+side*18, y-3,
                     fill='hotPink', lineWidth=3)
            drawLine(x+side*9, y+4,
                     x+side*17, y+7,
                     fill='hotPink', lineWidth=3)

    if name == 'Peacock':
        for i in range(5):
            drawLine(x-10+i*5, y-5,
                     x-15+i*7, y-23,
                     fill='blue', lineWidth=3)
            drawCircle(x-15+i*7, y-23, 3,
                       fill='gold')

    if name == 'Flamingo':
        drawLine(x+7, y-7, x+14, y-19,
                 fill='hotPink', lineWidth=4)
        drawCircle(x+14, y-20, 5, fill='hotPink')
        drawLine(x+17, y-19, x+23, y-17,
                 fill='black', lineWidth=2)

    if name == 'Crocodile':
        drawOvalBox(x+4, y-4, 15, 8,
                 fill='darkGreen', border='black')
        drawCircle(x+10, y-8, 2, fill='yellow')

    if name == 'Unicorn':
        drawPolygon(x-3, y-12,
                    x+2, y-29,
                    x+6, y-12,
                    fill='gold', border='orange')

    if name in ['Griffin', 'Golden Griffin']:
        drawPolygon(x+7, y-5,
                    x+18, y-2,
                    x+8, y+3,
                    fill='gold', border='black')

    if name == 'Magma Golem':
        drawLine(x-7, y-3, x-2, y+2,
                 fill='yellow', lineWidth=2)
        drawLine(x+2, y-5, x+7, y,
                 fill='yellow', lineWidth=2)
        drawCircle(x, y-9, 3, fill='orange')

    if name == 'Shadow Panther':
        drawLine(x-7, y-4, x-2, y,
                 fill='purple', lineWidth=2)
        drawLine(x+2, y-4, x+7, y,
                 fill='purple', lineWidth=2)

    if name == 'Ancient Guardian':
        drawPolygon(x-11, y-7,
                    x-7, y-15,
                    x, y-10,
                    x+7, y-15,
                    x+11, y-7,
                    fill='gold', border='purple')
        drawCircle(x, y, 4, fill='cyan')

    if name in ['Crystal Deer', 'Crystal Dragon']:
        drawPolygon(x-3, y-10,
                    x, y-20,
                    x+4, y-10,
                    fill='cyan', border='blue')
        drawPolygon(x+5, y+2,
                    x+11, y-5,
                    x+12, y+6,
                    fill='lightBlue', border='blue')

    if name in ['Galaxy Dragon', 'Cosmic Kitsune']:
        drawCircle(x-9, y-8, 2, fill='white')
        drawCircle(x+8, y+5, 2, fill='yellow')
        drawCircle(x+9, y-10, 2, fill='cyan')

    if name in ['Chick', 'Duckling', 'Penguin', 'Owl',
                'Phoenix', 'Thunder Bird', 'Peacock',
                'Flamingo', 'Star Phoenix']:
        drawLine(x-8, y-1, x-4, y+2,
                 fill='white', lineWidth=1)
        drawLine(x+8, y-1, x+4, y+2,
                 fill='white', lineWidth=1)

    if name in ['Kitten', 'Puppy', 'Mouse', 'Fox',
                'Raccoon', 'Red Panda', 'Frost Wolf',
                'Kitsune', 'Shadow Panther',
                'Celestial Fox', 'Cosmic Kitsune']:
        drawLine(x-8, y+1, x-15, y-1,
                 fill='white', lineWidth=1)
        drawLine(x-8, y+3, x-15, y+4,
                 fill='white', lineWidth=1)
        drawLine(x+8, y+1, x+15, y-1,
                 fill='white', lineWidth=1)
        drawLine(x+8, y+3, x+15, y+4,
                 fill='white', lineWidth=1)

    if name == 'Piglet':
        drawCircle(x, y+1, 5, fill='pink',
                   border='darkRed')
        drawCircle(x-2, y+1, 1, fill='darkRed')
        drawCircle(x+2, y+1, 1, fill='darkRed')

    if name == 'Mouse':
        drawCircle(x-9, y-15, 6, fill='lightPink',
                   border='gray')
        drawCircle(x+9, y-15, 6, fill='lightPink',
                   border='gray')
        drawLine(x+10, y+5, x+17, y+9,
                 fill='pink', lineWidth=2)

    if name in ['Raccoon', 'Red Panda']:
        drawLine(x-7, y-8, x-2, y-5,
                 fill='black', lineWidth=2)
        drawLine(x+2, y-5, x+7, y-8,
                 fill='black', lineWidth=2)

    if name in ['Dragon', 'Crystal Dragon',
                'Galaxy Dragon', 'Void Serpent',
                'Magma Golem']:
        for i in range(3):
            drawPolygon(x-8+i*7, y-9,
                        x-5+i*7, y-14,
                        x-2+i*7, y-9,
                        fill='white', border='black')

    if name in ['Deer', 'Crystal Deer', 'Lamb']:
        drawCircle(x-10, y+1, 1, fill='white')
        drawCircle(x+10, y+1, 1, fill='white')

    if name == 'Panda':
        drawOvalBox(x-8, y-7, 7, 8, fill='black',
                 rotateAngle=-20)
        drawOvalBox(x+1, y-7, 7, 8, fill='black',
                 rotateAngle=20)

    if rarity == 'Mythical':
        drawCircle(x-14, y-16, 2, fill='gold')
        drawCircle(x+14, y-16, 2, fill='white')
        drawCircle(x, y-25, 2, fill='cyan')

    drawCircle(x-4, y-4, 3, fill='white')
    drawCircle(x+4, y-4, 3, fill='white')
    drawCircle(x-4, y-4, 1, fill='black')
    drawCircle(x+4, y-4, 1, fill='black')

    drawCircle(x, y+2, 2, fill='black')
    drawLine(x, y+3, x, y+6,
             fill='black', lineWidth=1)

    if rarity == 'Rare':
        drawCircle(x-13, y-12, 2, fill='lightBlue')
    elif rarity == 'Epic':
        drawCircle(x+13, y-12, 3, fill='purple')
    elif rarity == 'Legendary':
        drawCircle(x-14, y-15, 3, fill='gold')
        drawCircle(x+14, y-15, 3, fill='gold')
    elif rarity == 'Mythical':
        drawCircle(x, y-17, 4, fill='gold')
        drawCircle(x, y-17, 2, fill='white')


# FOLLOWER PETS

def drawPets(app, playerX, playerY):
    if app.arloFound:
        x = playerX + 30
        y = playerY + 12

        drawCircle(x, y, 16, fill='gold')
        drawCircle(x, y, 12, fill='crimson',
                   border='gold', borderWidth=2)
        drawCircle(x-4, y-3, 3, fill='white')
        drawCircle(x+4, y-3, 3, fill='white')
        drawCircle(x-4, y-3, 1, fill='black')
        drawCircle(x+4, y-3, 1, fill='black')
        drawOvalBox(x+2, y-19, 12, 6,
                 fill='limeGreen', rotateAngle=-30)

    if app.eliFound:
        x = playerX - 30
        y = playerY + 12
        drawCircle(x, y, 18, fill='cyan', border='gold', borderWidth=3)
        drawCircle(x, y, 13, fill='royalBlue', border='white', borderWidth=1)
        drawCircle(x-5, y-3, 4, fill='white')
        drawCircle(x+5, y-3, 4, fill='white')
        drawCircle(x-5, y-3, 2, fill='black')
        drawCircle(x+5, y-3, 2, fill='black')
        drawPolygon(x-9, y-13, x-4, y-24, x, y-14,
                    x+5, y-25, x+10, y-13,
                    fill='gold', border='orange')

    if app.eganFound:
        # Egan follows the player as a tiny burger companion.
        x = playerX + 5
        y = playerY + 78
        drawOvalBox(x-19, y+8, 38, 10, fill='saddleBrown',
                    border='black', borderWidth=1)
        drawRect(x-18, y-2, 36, 12, fill='limeGreen',
                 border='darkGreen', borderWidth=1)
        drawRect(x-17, y-7, 34, 8, fill='gold',
                 border='darkOrange', borderWidth=1)
        drawOvalBox(x-19, y-15, 38, 15, fill='peru',
                    border='saddleBrown', borderWidth=1)
        for dx, dy in [(-9, -12), (0, -14), (9, -11)]:
            drawOvalBox(x+dx-2, y+dy-1, 4, 2, fill='ivory')
        drawCircle(x-6, y-4, 2, fill='black')
        drawCircle(x+6, y-4, 2, fill='black')
        drawLabel('EGAN', x, y+25, size=9, bold=True, fill='gold')

    for i in range(min(len(app.petInventory), 4)):
        pet = app.petInventory[i]
        x = playerX + 35 + i*35
        y = playerY + 42

        drawPetSkin(pet, x, y)


# PET INVENTORY


def drawInventory(app):
    drawRect(9, 10, 382, 380, fill='midnightBlue',
             border='gold', borderWidth=4)
    drawRect(14, 15, 372, 43, fill='darkGreen',
             border='limeGreen', borderWidth=1)
    drawLabel('PET COMPANIONS', 200, 36, size=21,
              bold=True, fill='white')
    drawLabel('OWNED: '+str(len(app.petInventory))+
              '     PASSIVE INCOME: +'+str(app.petBonus)+'/SEC',
              200, 75, size=10, bold=True, fill='gold')
    rarityColors = {'Common':'gray','Uncommon':'green','Rare':'blue',
                    'Epic':'purple','Legendary':'orange','Mythical':'red',
                    'SECRET':'gold','SECRET GOD':'cyan'}
    if len(app.petInventory) == 0:
        drawCircle(200, 174, 37, fill='darkSlateBlue',
                   border='lightBlue', borderWidth=3)
        drawLabel('?', 200, 174, size=36, bold=True, fill='white')
        drawLabel('No pets yet!', 200, 235, size=16,
                  bold=True, fill='white')
        drawLabel('Hatch eggs at your farm to discover companions.',
                  200, 258, size=9, fill='lightGray')
    else:
        start = app.inventoryScroll
        end = min(len(app.petInventory), start+18)
        for i in range(start, end):
            pet = app.petInventory[i]
            col, row = (i-start)%2, (i-start)//2
            x = 105 if col == 0 else 295
            y = 111+row*28
            edge = rarityColors.get(pet[1], 'gold')
            drawRect(x-86, y-11, 172, 24, fill='darkSlateGray',
                     border=edge, borderWidth=2)
            drawCircle(x-70, y, 8, fill=pet[3],
                       border='white', borderWidth=1)
            drawLabel(pet[0], x-22, y-4, size=8,
                      bold=True, fill='white')
            drawLabel('+'+str(pet[2])+'/s', x+57, y+5,
                      size=8, bold=True, fill='lightGreen')
            drawLabel(pet[4], x-22, y+6, size=7, fill='gold')
    drawLabel('UP / DOWN: SCROLL', 200, 365,
              size=9, bold=True, fill='gold')
    drawLabel('PRESS F TO CLOSE', 200, 380,
              size=9, bold=True, fill='white')



def drawPetIndex(app):
    drawRect(9, 10, 382, 380, fill='midnightBlue',
             border='gold', borderWidth=4)
    drawRect(14, 15, 372, 42, fill='darkSlateBlue',
             border='cyan', borderWidth=1)
    drawLabel('DISCOVERY INDEX', 200, 36, size=20,
              bold=True, fill='white')
    discovered = sum(1 for name in app.petCollection
                     if app.petCollection[name] > 0)
    drawLabel('DISCOVERED: '+str(discovered)+' / '+str(len(app.petData)),
              200, 70, size=11, bold=True, fill='gold')
    rarityColors = {'Common':'gray','Uncommon':'green','Rare':'blue',
                    'Epic':'purple','Legendary':'orange','Mythical':'red'}
    for i, pet in enumerate(app.petData):
        name, rarity = pet[0], pet[1]
        count = app.petCollection.get(name, 0)
        column, row = i//20, i%20
        x, y = (105 if column == 0 else 295), 91+row*11
        drawCircle(x-82, y, 3, fill=rarityColors[rarity])
        drawLabel((name if count else '???')+' x'+str(count),
                  x, y, size=7, bold=(count>0),
                  fill='white' if count else 'gray')
    drawLabel("ARLO'S SON: "+('FOUND' if app.arloFound else '???'),
              200, 326, size=9, bold=True, fill='gold')
    drawLabel('ELI: '+('FOUND' if app.eliFound else '???'),
              200, 340, size=9, bold=True, fill='cyan')
    drawLabel('EGAN: '+('FOUND' if app.eganFound else '???'),
              200, 353, size=9, bold=True, fill='peru')
    drawLabel('PRESS I TO CLOSE', 200, 378,
              size=9, bold=True, fill='white')



def drawHUD(app):
    # Compact top bar with distinct resource cards.
    drawRect(0, 0, 600, 38, fill='midnightBlue')
    drawRect(0, 35, 600, 3, fill='gold')
    drawLabel('HATCH & RUN', 300, 11, size=15,
              bold=True, fill='white')
    worldName = ['WORLD 1', 'STARFALL', 'CHRISTMAS'][app.currentWorld-1]
    drawLabel(worldName, 300, 27, size=8, bold=True, fill='gold')

    eggTitle = 'EGGS' if app.currentWorld == 1 else (
        'STAR EGGS' if app.currentWorld == 2 else 'SNOW EGGS')
    drawRect(7, 44, 140, 39, fill='darkSlateBlue',
             border='lightBlue', borderWidth=1)
    drawLabel(eggTitle, 77, 54, size=8, bold=True, fill='lightBlue')
    drawLabel(str(app.eggs), 77, 70, size=16, bold=True, fill='white')

    drawRect(155, 44, 140, 39, fill='darkGreen',
             border='limeGreen', borderWidth=1)
    drawLabel('COINS', 225, 54, size=8, bold=True, fill='lightGreen')
    drawLabel(str(app.coins), 225, 70, size=16, bold=True, fill='gold')

    readyCount = sum(1 for egg in app.farmEggs
                     if egg[2] >= app.hatchTime)
    drawRect(303, 44, 140, 39, fill='saddleBrown',
             border='gold', borderWidth=1)
    drawLabel('FARM', 373, 54, size=8, bold=True, fill='white')
    drawLabel(str(readyCount)+' READY', 373, 70,
              size=9, bold=True, fill='gold')

    drawRect(451, 44, 142, 39, fill='darkSlateGray',
             border='silver', borderWidth=1)
    drawLabel('PETS', 522, 54, size=8, bold=True, fill='white')
    drawLabel(str(len(app.petInventory)), 522, 70,
              size=15, bold=True, fill='white')

    # Message ribbon.
    drawRect(18, 91, 564, 25, fill='white',
             border='darkSlateGray', borderWidth=1)
    drawLabel(app.message, 300, 104, size=8,
              bold=True, fill='black')

    # Income strip.
    drawRect(18, 121, 564, 25, fill='midnightBlue',
             border='gold', borderWidth=1)
    drawLabel('INCOME', 90, 133, size=8, bold=True, fill='gold')
    drawLabel('+'+str(app.eggRate)+' eggs/s', 250, 133,
              size=9, bold=True, fill='white')
    drawLabel('+'+str(app.coinRate+app.petBonus)+' coins/s',
              480, 133, size=9, bold=True, fill='lightGreen')

    if app.showControls:
        drawRect(8, 369, 584, 25, fill='midnightBlue',
                 border='gold', borderWidth=1)
        drawLabel('WASD MOVE  |  E INTERACT  |  G BOSS',
                  300, 378, size=8, bold=True, fill='white')
        drawLabel('B SHOP  |  I INDEX  |  F PETS  |  C HATS',
                  300, 389, size=8, bold=True, fill='gold')



def drawShop(app):
    drawRect(10, 12, 380, 376, fill='midnightBlue',
             border='gold', borderWidth=4)
    drawRect(15, 17, 370, 48, fill='darkGreen',
             border='limeGreen', borderWidth=1)
    drawLabel('UPGRADE SHOP', 200, 39, size=23,
              bold=True, fill='white')
    drawLabel('YOUR COINS: '+str(app.coins), 200, 77,
              size=12, bold=True, fill='gold')
    items = [
        ['EGG FARM  +1 EGG/SEC', app.farmCost, 'lightBlue'],
        ['GOLDEN FARM  +5 EGGS/SEC', app.goldenCost, 'gold'],
        ['BETTER COLLECTOR', app.clickCost, 'lightGreen'],
        ['SHIELD', app.shieldCost, 'plum'],
        ['LUCKY CHARM', app.luckCost, 'lavender']
    ]
    for i, item in enumerate(items):
        y = 91+i*48
        drawRect(27, y, 346, 41, fill='darkSlateGray',
                 border=item[2], borderWidth=2)
        drawCircle(48, y+20, 11, fill=item[2],
                   border='white', borderWidth=1)
        drawLabel(str(i+1), 48, y+20, size=10,
                  bold=True, fill='black')
        drawLabel(item[0], 165, y+14, size=9,
                  bold=True, fill='white')
        drawLabel('COST: '+str(item[1]), 165, y+29,
                  size=8, bold=True, fill='gold')
        drawRect(315, y+7, 48, 27, fill='darkGreen',
                 border='limeGreen', borderWidth=1)
        drawLabel('BUY', 339, y+21, size=10,
                  bold=True, fill='white')
    drawLabel('SHIELDS: '+str(app.shields)+'   LUCK: '+str(app.luckLevel),
              200, 342, size=10, bold=True, fill='cyan')
    drawLabel('PITY: RARE 20  |  EPIC 60  |  LEGENDARY 150',
              200, 359, size=8, bold=True, fill='white')
    drawLabel('PRESS B TO CLOSE', 200, 378,
              size=9, bold=True, fill='gold')



def drawHatMenu(app):
    drawRect(10, 12, 380, 376, fill='midnightBlue',
             border='cyan', borderWidth=4)
    drawRect(15, 17, 370, 45, fill='darkSlateBlue',
             border='lightBlue', borderWidth=1)
    drawLabel('HAT COLLECTION', 200, 39, size=22,
              bold=True, fill='white')
    drawLabel('COINS: '+str(app.coins)+'   EQUIPPED: '+app.equippedHat,
              200, 78, size=9, bold=True, fill='gold')
    for i, hat in enumerate(app.hats):
        y = 94+i*42
        owned = hat[2]
        selected = hat[0] == app.equippedHat
        drawRect(29, y, 342, 35,
                 fill='darkGreen' if selected else 'darkSlateGray',
                 border='gold' if selected else 'gray',
                 borderWidth=2)
        drawCircle(52, y+17, 10,
                   fill=['crimson','forestGreen','saddleBrown',
                         'black','gold','cyan'][i],
                   border='white')
        drawLabel(hat[0], 160, y+17, size=10,
                  bold=True, fill='white')
        status = 'EQUIPPED' if selected else (
            'EQUIP' if owned else 'BUY '+str(hat[1]))
        drawLabel(status, 310, y+17, size=9,
                  bold=True, fill='gold' if owned else 'lightGreen')
    drawLabel('CLICK A HAT TO BUY OR EQUIP', 200, 365,
              size=9, bold=True, fill='white')
    drawLabel('PRESS C TO CLOSE', 200, 380,
              size=9, bold=True, fill='cyan')



def redrawAll(app):
    if not app.started:
        # Dramatic title screen.
        drawRect(0, 0, 600, 400, fill='midnightBlue')
        drawCircle(300, 145, 145, fill='darkViolet', opacity=18)
        drawCircle(300, 145, 108, fill='royalBlue', opacity=16)
        for sx, sy, radius in [(134,40,2),(180,95,2),(430,50,2),
                               (460,150,3),(155,220,2),(410,260,2),
                               (220,310,2),(370,340,2),(300,55,2)]:
            drawCircle(sx, sy, radius, fill='white')
        # Decorative eggs around the logo.
        for ex, ey, color in [(162,150,'gold'),(438,150,'cyan'),
                              (205,230,'crimson'),(395,230,'purple')]:
            drawOval(ex, ey+5, 32, 42, fill=color,
                     border='white', borderWidth=2)
            drawOval(ex-6, ey-4, 8, 16, fill='white', opacity=70)
        drawRect(112, 12, 376, 376, fill=None,
                 border='gold', borderWidth=4)
        drawRect(120, 20, 360, 360, fill=None,
                 border='white', borderWidth=1)
        drawLabel('HATCH AND RUN', 300, 83,
                  size=30, bold=True, fill='white')
        drawLabel('OPEN WORLD EDITION', 300, 112,
                  size=16, bold=True, fill='cyan')
        drawLabel('ULTRA DELUXE', 300, 137,
                  size=18, bold=True, fill='gold')
        drawLine(172, 162, 428, 162, fill='gold', lineWidth=2)
        drawLabel('THREE WORLDS  â€¢  HUNDREDS OF DISCOVERIES',
                  300, 190, size=9, bold=True, fill='white')
        drawLabel('HATCH PETS  â€¢  FIND SECRETS  â€¢  EXPLORE',
                  300, 208, size=9, bold=True, fill='lightBlue')
        drawRect(161, 245, 278, 60, fill='gold',
                 border='white', borderWidth=4)
        drawRect(168, 252, 264, 46, fill='darkGreen',
                 border='darkSlateGray', borderWidth=1)
        drawLabel('PRESS RETURN TO PLAY', 300, 275,
                  size=17, bold=True, fill='white')
        drawLabel('WASD / ARROWS TO MOVE', 300, 335,
                  size=10, bold=True, fill='lightGray')
        drawLabel('YOUR ADVENTURE NEVER ENDS', 300, 358,
                  size=10, bold=True, fill='gold')
        return

    camX = max(0, min(app.worldWidth-600, app.playerX-300))
    camY = max(0, min(app.worldHeight-400, app.playerY-200))
    drawWorld(app, camX, camY)
    screenX, screenY = app.playerX-camX, app.playerY-camY
    drawPets(app, screenX, screenY)
    drawPlayer(app, screenX, screenY)

    if app.showHUD:
        drawHUD(app)
    if app.shopOpen:
        drawShop(app)
    if app.indexOpen:
        drawPetIndex(app)
    if app.inventoryOpen:
        drawInventory(app)
    if app.hatMenuOpen:
        drawHatMenu(app)
    if app.gameOver:
        drawRect(125, 135, 350, 125, fill='midnightBlue',
                 border='gold', borderWidth=4)
        drawLabel(app.message, 300, 174, size=16,
                  bold=True, fill='white')
        drawLabel('EGG MILLIONAIRE!', 300, 212,
                  size=18, bold=True, fill='gold')


def hatchEgg(app, eggType=0):
    # Luck improves the odds of every higher rarity.
    app.hatchCount += 1
    app.hatchesSinceRare += 1
    app.hatchesSinceEpic += 1
    app.hatchesSinceLegendary += 1

    luck = min(app.luckLevel, 30)
    roll = random.randint(1, 10000)

    mythicalChance = 5 + luck*3
    legendaryChance = 45 + luck*6
    epicChance = 250 + luck*15
    rareChance = 900 + luck*35
    uncommonChance = 2500 + luck*50

    # Pity guarantees a minimum rarity after a long unlucky streak.
    if app.hatchesSinceLegendary >= 150:
        rarity = 'Legendary'
    elif app.hatchesSinceEpic >= 60:
        rarity = 'Epic'
    elif app.hatchesSinceRare >= 20:
        rarity = 'Rare'
    elif roll <= mythicalChance:
        rarity = 'Mythical'
    elif roll <= mythicalChance + legendaryChance:
        rarity = 'Legendary'
    elif roll <= mythicalChance + legendaryChance + epicChance:
        rarity = 'Epic'
    elif roll <= mythicalChance + legendaryChance + epicChance + rareChance:
        rarity = 'Rare'
    elif roll <= (mythicalChance + legendaryChance + epicChance
                  + rareChance + uncommonChance):
        rarity = 'Uncommon'
    else:
        rarity = 'Common'

    if rarity in ['Rare', 'Epic', 'Legendary', 'Mythical']:
        app.hatchesSinceRare = 0
    if rarity in ['Epic', 'Legendary', 'Mythical']:
        app.hatchesSinceEpic = 0
    if rarity in ['Legendary', 'Mythical']:
        app.hatchesSinceLegendary = 0

    possiblePets = []
    for pet in app.petData:
        if pet[1] == rarity:
            possiblePets.append(pet)

    chosenPet = random.choice(possiblePets)
    petName = chosenPet[0]
    bonus = chosenPet[2]

    variantRoll = random.randint(1, 100)
    if variantRoll <= 1:
        variant = 'Diamond'
        multiplier = 5
    elif variantRoll <= 5:
        variant = 'Rainbow'
        multiplier = 3
    elif variantRoll <= 15:
        variant = 'Golden'
        multiplier = 2
    else:
        variant = 'Normal'
        multiplier = 1

    petIncome = bonus * multiplier
    app.petBonus += petIncome
    app.petCount += 1
    app.petCollection[petName] += 1
    app.petInventory.append([
        petName, rarity, petIncome, chosenPet[3], variant
    ])

    app.lastPet = petName
    app.lastRarity = rarity
    app.lastVariant = variant
    eggName = ''
    if app.currentWorld in (2, 3):
        eggList = app.world2EggTypes if app.currentWorld == 2 else app.world3EggTypes
        eggName = eggList[eggType][0] + ': '
    app.message = eggName + petName + '! ' + rarity + '! +' + str(petIncome) + ' coins/s!'


# FARM ACTION

def useFarm(app):
    for egg in app.farmEggs[:]:
        if distance(app.playerX, app.playerY,
                    egg[0], egg[1]) <= 45:
            if egg[2] >= app.hatchTime:
                app.farmEggs.remove(egg)
                hatchEgg(app, egg[3] if len(egg) > 3 else 0)
                return
            else:
                app.message = 'This egg is still hatching!'
                return

    if app.eggs <= 0:
        app.message = 'Find eggs around the map first!'
        return

    for sx, sy in app.farmSlots:
        occupied = False

        for egg in app.farmEggs:
            if egg[0] == sx and egg[1] == sy:
                occupied = True

        if not occupied:
            eggType = random.randint(0, 2) if app.currentWorld in (2, 3) else 0
            app.farmEggs.append([sx, sy, 0, eggType])
            app.eggs -= 1
            if app.currentWorld in (2, 3):
                eggList = app.world2EggTypes if app.currentWorld == 2 else app.world3EggTypes
                app.message = eggList[eggType][0] + ' placed! Wait 10 seconds!'
            else:
                app.message = 'Egg placed! Wait 10 seconds!'
            return

    app.message = 'Your farm is full!'


# NPC QUESTS

def interactNPC(app):
    for npc in app.npcs:
        if distance(app.playerX, app.playerY,
                    npc[0], npc[1]) < 65:

            if npc[2] == 'FARMER':
                if app.questEggs >= 10:
                    app.coins += 500
                    app.eggs += 10
                    app.questEggs = 0
                    app.message = 'FARMER QUEST COMPLETE! +500 COINS!'
                else:
                    needed = 10-app.questEggs
                    app.message = 'FARMER: Collect ' + str(needed) + ' more eggs!'

                return True

            elif npc[2] == 'EXPLORER':
                if app.chestsOpened >= 3:
                    app.coins += 1500
                    app.eggs += 15
                    app.chestsOpened -= 3
                    app.message = 'EXPLORER QUEST COMPLETE! +1500 COINS!'
                else:
                    needed = 3-app.chestsOpened
                    app.message = 'EXPLORER: Find ' + str(needed) + ' more chests!'

                return True

            elif npc[2] == 'GUARDIAN':
                if app.bossDefeated and not app.questBossDone:
                    app.coins += 5000
                    app.eggs += 50
                    app.questBossDone = True
                    app.message = 'GUARDIAN QUEST COMPLETE! +5000 COINS!'
                elif app.questBossDone:
                    app.message = 'GUARDIAN: You have saved the valley!'
                else:
                    app.message = 'GUARDIAN: Defeat the World Boss!'

                return True

    return False


# CHEST ACTION

def openChest(app):
    for chest in app.chests:
        if distance(app.playerX, app.playerY,
                    chest[0], chest[1]) < 55:

            if chest[2]:
                app.message = 'This chest is empty!'
                return True

            chest[2] = True
            app.chestsOpened += 1

            rewardCoins = random.randint(100, 500)
            rewardEggs = random.randint(2, 6)

            app.coins += rewardCoins
            app.eggs += rewardEggs

            app.message = 'CHEST FOUND! +' + str(rewardCoins) + ' COINS!'
            return True

    return False


# SECRET PET ACTION

def collectSecretEgg(app):
    if app.secretEgg is None:
        return False

    if distance(app.playerX, app.playerY,
                app.secretEgg[0],
                app.secretEgg[1]) < 55:

        app.secretEgg = None
        app.arloFound = True

        app.petCount += 1
        app.petBonus += app.arloIncome

        app.lastPet = "Arlo's Son"
        app.lastRarity = 'SECRET GOD'
        app.lastVariant = 'APPLE'

        app.message = "YOU FOUND ARLO'S SON! +10000 COINS/SEC!"
        return True

    return False


def spawnEganBurger(app):
    if app.currentWorld != 3 or app.eganFound or app.eganSpawn is not None:
        return
    # Hidden in one of the snowy corners of Christmas Wonderland.
    app.eganSpawn = random.choice([
        (180, 180), (1820, 180), (180, 1820),
        (1820, 1820), (1000, 300), (1000, 1700)
    ])
    app.message = 'A SECRET BURGER HAS APPEARED IN CHRISTMAS WONDERLAND!'


def drawEganBurger(app, camX, camY):
    if app.currentWorld != 3 or app.eganSpawn is None:
        return
    x = app.eganSpawn[0] - camX
    y = app.eganSpawn[1] - camY
    drawCircle(x, y, 43, fill='gold', opacity=25)
    # Top bun, lettuce, cheese, patty, and bottom bun.
    drawOvalBox(x-25, y-21, 50, 25, fill='peru',
                border='saddleBrown', borderWidth=3)
    for dx, dy in [(-13, -14), (0, -17), (13, -13), (5, -8)]:
        drawOvalBox(x+dx-2, y+dy-1, 4, 2, fill='ivory')
    drawRect(x-27, y+2, 54, 7, fill='limeGreen', border='darkGreen')
    drawRect(x-24, y+8, 48, 7, fill='gold', border='darkOrange')
    drawRect(x-23, y+14, 46, 9, fill='saddleBrown', border='black')
    drawOvalBox(x-25, y+20, 50, 12, fill='peru', border='saddleBrown')
    drawCircle(x-8, y-4, 3, fill='white')
    drawCircle(x+8, y-4, 3, fill='white')
    drawCircle(x-8, y-4, 1, fill='black')
    drawCircle(x+8, y-4, 1, fill='black')
    drawLabel('SECRET PET', x, y-55, size=13, bold=True, fill='gold')
    drawLabel('EGAN', x, y+40, size=17, bold=True, fill='saddleBrown')
    drawLabel('PRESS E', x, y+60, size=11, bold=True, fill='white')


def drawGarretCage(app, camX, camY):
    if app.currentWorld != 3:
        return

    x = app.garretX - camX
    y = app.garretY - camY

    # Snowy platform beneath the cage.
    drawOval(x, y+42, 145, 28, fill='lightBlue', opacity=55)
    drawRect(x-58, y-48, 116, 94, fill='sienna',
             border='saddleBrown', borderWidth=4)

    # Garret, visible behind the bars.
    drawCircle(x, y-20, 15, fill='peachPuff', border='sienna')
    drawCircle(x-5, y-23, 2, fill='black')
    drawCircle(x+5, y-23, 2, fill='black')
    drawLine(x-4, y-13, x+4, y-13, fill='darkRed', lineWidth=2)
    drawRect(x-13, y-5, 26, 34, fill='royalBlue', border='navy')
    drawLine(x-13, y+3, x-23, y+19, fill='peachPuff', lineWidth=5)
    drawLine(x+13, y+3, x+23, y+19, fill='peachPuff', lineWidth=5)

    # Heavy metal bars and a locked front gate.
    for dx in [-48, -24, 0, 24, 48]:
        drawLine(x+dx, y-48, x+dx, y+46,
                 fill='silver', lineWidth=5)
        drawLine(x+dx-2, y-48, x+dx-2, y+46,
                 fill='gray', lineWidth=1)
    drawLine(x-58, y-48, x+58, y-48,
             fill='gray', lineWidth=7)
    drawLine(x-58, y+46, x+58, y+46,
             fill='gray', lineWidth=7)
    drawRect(x+28, y-5, 13, 18, fill='gold', border='darkGoldenrod')
    drawCircle(x+34, y+4, 3, fill='black')

    drawLabel('GARRET', x, y-75, size=17, bold=True, fill='black')
    drawLabel('HELP! I AM TRAPPED!', x, y+68,
              size=11, bold=True, fill='darkRed')
    drawLabel('PRESS E TO TALK', x, y+84,
              size=10, bold=True, fill='white')


def interactGarret(app):
    if app.currentWorld != 3:
        return False
    if distance(app.playerX, app.playerY,
                app.garretX, app.garretY) > 105:
        return False
    app.garretTalkedTo = True
    app.message = 'GARRET: Thank goodness! I have been stuck in this cage!'
    return True


def collectEganBurger(app):
    if app.currentWorld != 3 or app.eganSpawn is None:
        return False
    if distance(app.playerX, app.playerY,
                app.eganSpawn[0], app.eganSpawn[1]) >= 65:
        return False
    app.eganSpawn = None
    app.eganFound = True
    app.petCount += 1
    app.petBonus += app.eganIncome
    app.petCollection['Egan'] += 1
    app.petInventory.append([
        'Egan', 'SECRET', app.eganIncome, 'peru', 'Burger'
    ])
    app.lastPet = 'Egan'
    app.lastRarity = 'SECRET PET'
    app.lastVariant = 'BURGER'
    app.message = 'YOU FOUND EGAN THE BURGER! +100,000 COINS/SEC!'
    return True


def unlockEliSecret(app):
    # ELI is deliberately not spawned in the world. The only way to
    # discover this pet is pressing the backslash key (\\).
    if app.eliFound:
        app.message = 'ELI HAS ALREADY JOINED YOU!'
        return

    app.eliFound = True
    app.eliEgg = None
    app.petCount += 1
    app.petBonus += app.eliIncome
    app.petCollection['ELI'] = 1
    app.petInventory.append([
        'ELI', 'SECRET GOD', app.eliIncome, 'cyan', 'ELI'
    ])
    app.lastPet = 'ELI'
    app.lastRarity = 'SECRET GOD'
    app.lastVariant = 'ULTIMATE'
    app.message = 'ULTIMATE SECRET UNLOCKED: ELI! +1,000,000,000 COINS/SEC!'


# BOSS FIGHT

def challengeBoss(app):
    if distance(app.playerX, app.playerY,
                app.bossX, app.bossY) > 90:

        if (abs(app.playerX-app.enemyBaseX) < 100 and
            abs(app.playerY-app.enemyBaseY) < 100):

            if app.enemyEggs > 0:
                app.enemyEggs -= 1
                app.eggs += 1
                app.coins += 10
                app.message = 'You stole an egg!'
            else:
                app.message = 'Enemy has no eggs!'
        else:
            app.message = 'Find the World Boss or enemy base!'
        return

    if app.bossDefeated:
        app.message = 'This world boss is already defeated!'
        return

    if app.bossCooldown > 0:
        app.message = 'Wait before challenging again!'
        return

    app.bossCooldown = 30
    app.bossHealth -= 1

    if app.shields > 0:
        app.shields -= 1
        app.message = 'Your shield protected you!'
    else:
        app.coins = max(0, app.coins-50)
        app.message = 'The boss took 50 coins!'

    if app.bossHealth <= 0:
        app.bossDefeated = True
        app.bossReward = True

        if app.currentWorld == 1:
            app.world2Unlocked = True
            app.coins += 5000
            app.eggs += 50
            app.message = 'WORLD 1 CLEARED! WORLD 2 PORTAL UNLOCKED! +5000 COINS!'
        elif app.currentWorld == 2:
            app.world2BossDefeated = True
            app.world3Unlocked = True
            app.coins += 15000
            app.eggs += 100
            app.message = 'WORLD 2 TITAN DEFEATED! WORLD 3 CHRISTMAS PORTAL UNLOCKED!'
        else:
            app.world3BossDefeated = True
            app.coins += 50000
            app.eggs += 250
            app.message = 'SANTA GUARDIAN DEFEATED! +50000 COINS AND 250 EGGS!'


# WORLD TRAVEL

def travelWorld(app):
    if distance(app.playerX, app.playerY, 370, 450) > 85:
        return False

    if app.currentWorld == 1:
        if not app.world2Unlocked:
            app.message = 'Defeat the World 1 Boss to unlock World 2!'
            return True
        nextWorld = 2
    elif app.currentWorld == 2:
        nextWorld = 3 if app.world3Unlocked else 1
    else:
        nextWorld = 1

    app.currentWorld = nextWorld
    if nextWorld == 1:
        app.petData = app.world1PetData
        app.bossDefeated = True
        app.bossHealth = 0
        app.bossX, app.bossY = 1000, 1000
        app.message = 'WELCOME BACK TO WORLD 1!'
    elif nextWorld == 2:
        app.petData = app.world2PetData
        app.bossDefeated = app.world2BossDefeated
        app.bossHealth = 8 if not app.world2BossDefeated else 0
        app.bossX, app.bossY = 1500, 1000
        app.message = 'WELCOME TO WORLD 2: STARFALL REALM!'
    else:
        app.petData = app.world3PetData
        app.bossDefeated = app.world3BossDefeated
        app.bossHealth = 12 if not app.world3BossDefeated else 0
        app.bossX, app.bossY = 1500, 1000
        app.equippedHat = 'Santa Hat'
        app.message = 'WELCOME TO CHRISTMAS WONDERLAND! SANTA HAT EQUIPPED!'

    app.bossCooldown = 0
    app.worldEggs = [[random.randint(50, 1950), random.randint(50, 1950)]
                     for i in range(app.maxWorldEggs)]
    app.playerX, app.playerY = 300, 450
    app.moveX = 0
    app.moveY = 0
    return True


# KEYBOARD


def onKeyPress(app, key):
    if not app.started:
        if key in ('enter', 'return', 'space'):
            app.started = True
            app.message = 'Welcome to Hatch and Run!'
        return

    if app.gameOver:
        return

    if key in ('left', 'a'):
        app.moveX = -1
    elif key in ('right', 'd'):
        app.moveX = 1
    elif key in ('up', 'w'):
        app.moveY = -1
    elif key in ('down', 's'):
        app.moveY = 1


    if key == 'p':
        app.coins += 1000000000000
        app.message = 'CHEAT: + 1,000,000,000,000 COINS!'
        return

    # SECRET ELI UNLOCK: press the backslash key (\\).
    if key == '\\':
        unlockEliSecret(app)
        return

    if key == 't':
        app.showHUD = not app.showHUD
        return

    if key == 'h':
        app.showControls = not app.showControls
        return

    # C OPENS THE HAT COLLECTION AND EQUIP MENU.
    if key == 'c':
        app.hatMenuOpen = not app.hatMenuOpen
        app.shopOpen = False
        app.indexOpen = False
        app.inventoryOpen = False
        app.moveX = 0
        app.moveY = 0
        return

    # F OPENS AND CLOSES PET INVENTORY
    if key == 'f':
        app.inventoryOpen = not app.inventoryOpen
        app.shopOpen = False
        app.indexOpen = False
        app.moveX = 0
        app.moveY = 0
        app.inventoryScroll = 0
        return

    # SCROLL THROUGH INVENTORY
    if app.inventoryOpen:
        if key == 'down':
            app.inventoryScroll = min(
                max(0, len(app.petInventory)-18),
                app.inventoryScroll+2
            )
        elif key == 'up':
            app.inventoryScroll = max(
                0, app.inventoryScroll-2
            )
        return

    if key == 'i':
        app.indexOpen = not app.indexOpen
        app.shopOpen = False
        app.inventoryOpen = False
        app.moveX = 0
        app.moveY = 0
        return

    if key == 'b':
        app.shopOpen = not app.shopOpen
        app.indexOpen = False
        app.inventoryOpen = False
        app.moveX = 0
        app.moveY = 0
        return

    if app.shopOpen or app.indexOpen or app.hatMenuOpen:
        return

    if key == '0':
        if app.currentWorld == 1:
            app.world2Unlocked = True
            app.message = 'WORLD 2 PORTAL ACTIVATED! Go to the portal and press E!'
        elif app.currentWorld == 2:
            app.world3Unlocked = True
            app.message = 'CHRISTMAS WORLD PORTAL ACTIVATED! Go to the portal and press E!'
        else:
            app.world2Unlocked = True
            app.world3Unlocked = True
            app.message = 'ALL WORLD PORTALS ACTIVATED!'
        return

    if key == '1':
        app.playerX = 250
        app.playerY = 450
        app.message = 'Teleported to your base!'
        return

    elif key == '2':
        app.playerX = 1600
        app.playerY = 400
        app.message = 'Teleported to the Desert!'
        return

    elif key == '3':
        app.playerX = 400
        app.playerY = 1500
        app.message = 'Teleported to the Snow Forest!'
        return

    elif key == '4':
        app.playerX = 1600
        app.playerY = 1500
        app.message = 'Teleported to Crystal Valley!'
        return

    # Movement is handled only by onKeyHold, so releasing a key
    # immediately stops movement instead of leaving a direction stuck.

    elif key == 'e':
        if travelWorld(app):
            return

        if collectSecretEgg(app):
            return

        if interactGarret(app):
            return

        if collectEganBurger(app):
            return

        if interactNPC(app):
            return

        if openChest(app):
            return

        if (abs(app.playerX-app.farmX) < 125 and
            abs(app.playerY-app.farmY) < 105):
            useFarm(app)
        else:
            collected = False

            for egg in app.worldEggs[:]:
                if distance(app.playerX, app.playerY,
                            egg[0], egg[1]) < 40:

                    app.worldEggs.remove(egg)
                    app.eggs += app.clickPower
                    app.coins += 2
                    app.questEggs += 1

                    app.message = ('Found Starfall Eggs! +' if app.currentWorld == 2 else ('Found Christmas Eggs! +' if app.currentWorld == 3 else 'Found eggs! +')) + str(app.clickPower) + '!'
                    collected = True
                    break

            if not collected:
                app.message = 'Nothing nearby! Explore!'

    elif key == 'g':
        challengeBoss(app)



def onKeyRelease(app, key):
    if not app.started:
        return
    if key in ('left', 'a') and app.moveX < 0:
        app.moveX = 0
    elif key in ('right', 'd') and app.moveX > 0:
        app.moveX = 0
    elif key in ('up', 'w') and app.moveY < 0:
        app.moveY = 0
    elif key in ('down', 's') and app.moveY > 0:
        app.moveY = 0



# GAME LOOP

def onStep(app):
    if not app.started:
        return
    if app.gameOver:
        return

    if (not app.shopOpen and not app.indexOpen
            and not app.inventoryOpen and not app.hatMenuOpen):
        dx = app.moveX
        dy = app.moveY

        if dx != 0 and dy != 0:
            dx *= 0.7071
            dy *= 0.7071

        # Sprint was removed, so always use the normal walking speed.
        currentSpeed = app.speed

        app.playerX += dx*currentSpeed
        app.playerY += dy*currentSpeed

        app.playerX = max(20, min(app.worldWidth-20,
                                  app.playerX))
        app.playerY = max(20, min(app.worldHeight-20,
                                  app.playerY))

    app.tick += 1

    if app.tick >= 30:
        app.tick = 0
        app.eggs += app.eggRate
        app.coins += app.coinRate + app.petBonus

    for egg in app.farmEggs:
        if egg[2] < app.hatchTime:
            egg[2] += 1

    app.eggSpawnTimer += 1

    if app.eggSpawnTimer >= 60:
        app.eggSpawnTimer = 0

        if len(app.worldEggs) < app.maxWorldEggs:
            app.worldEggs.append([
                random.randint(50, 1950),
                random.randint(50, 1950)
            ])

    if not app.arloFound and app.secretEgg is None:
        app.secretEggTimer += 1

        if app.secretEggTimer >= 300:
            app.secretEggTimer = 0
            spawnSecretEgg(app)

    if app.currentWorld == 3 and not app.eganFound and app.eganSpawn is None:
        app.eganSpawnTimer += 1
        if app.eganSpawnTimer >= 600:
            app.eganSpawnTimer = 0
            spawnEganBurger(app)

    if app.bossCooldown > 0:
        app.bossCooldown -= 1

    # There is no victory condition: the game is designed to continue
    # indefinitely, even after collecting 1,000 or more eggs.
    if app.eggs >= 1000 and not app.reachedEggMilestone:
        app.reachedEggMilestone = True
        app.message = '1,000 EGGS COLLECTED! Keep exploring!'


# SHOP PURCHASES

def onMousePress(app, x, y):
    if not app.started:
        if 170 <= x <= 430 and 245 <= y <= 303:
            app.started = True
            app.message = 'Welcome to Hatch and Run!'
        return

    if app.hatMenuOpen:
        for i in range(len(app.hats)):
            yTop = 96 + i*42
            if 32 <= x <= 368 and yTop <= y <= yTop+36:
                hat = app.hats[i]
                if hat[2]:
                    app.equippedHat = hat[0]
                    app.message = hat[0] + ' equipped!'
                elif app.coins >= hat[1]:
                    app.coins -= hat[1]
                    hat[2] = True
                    app.equippedHat = hat[0]
                    app.message = 'You bought and equipped ' + hat[0] + '!'
                else:
                    app.message = 'Not enough coins for that hat!'
                return
        return

    if not app.shopOpen:
        return

    if 30 <= x <= 370 and 80 <= y <= 128:
        if app.coins >= app.farmCost:
            app.coins -= app.farmCost
            app.eggRate += 1
            app.farmLevel += 1
            app.farmCost *= 2
            app.message = 'Egg farm upgraded!'
        else:
            app.message = 'Not enough coins!'

    elif 30 <= x <= 370 and 135 <= y <= 183:
        if app.coins >= app.goldenCost:
            app.coins -= app.goldenCost
            app.eggRate += 5
            app.goldenLevel += 1
            app.goldenCost *= 2
            app.message = 'Golden farm upgraded!'
        else:
            app.message = 'Not enough coins!'

    elif 30 <= x <= 370 and 190 <= y <= 238:
        if app.coins >= app.clickCost:
            app.coins -= app.clickCost
            app.clickPower += 1
            app.clickLevel += 1
            app.clickCost = int(app.clickCost*1.7)
            app.message = 'Collector upgraded!'
        else:
            app.message = 'Not enough coins!'

    elif 30 <= x <= 370 and 245 <= y <= 293:
        if app.coins >= app.shieldCost:
            app.coins -= app.shieldCost
            app.shields += 1
            app.shieldCost = int(app.shieldCost*1.5)
            app.message = 'Shield purchased!'
        else:
            app.message = 'Not enough coins!'

    elif 30 <= x <= 370 and 300 <= y <= 348:
        if app.coins >= app.luckCost:
            if app.luckLevel >= 30:
                app.message = 'Luck is already maxed!'
                return
            app.coins -= app.luckCost
            app.luckLevel += 1
            app.luckCost = int(app.luckCost*1.8)
            app.message = 'Luck upgraded! Better rare pet odds!'
        else:
            app.message = 'Not enough coins!'


def main():
    # Wider landscape viewport: world objects retain their original pixel sizes.
    runApp(width=600, height=400)


main()
