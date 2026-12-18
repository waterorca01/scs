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
    # Ground shadow makes the character appear raised above the map.
    drawOval(x-15, y+16, 30, 9, fill='darkSlateGray',
             opacity=35)
    drawLine(x-6, y+12, x-8, y+21,
             fill='black', lineWidth=5)
    drawLine(x+6, y+12, x+8, y+21,
             fill='black', lineWidth=5)

    # Front face and darker side give the shirt a blocky 3D look.
    drawPolygon(x-11, y-3, x+11, y-3, x+16, y+2,
                x+16, y+24, x-6, y+24, x-11, y+19,
                fill='navy', border='black')
    drawRect(x-11, y-3, 22, 22,
             fill='blue', border='black')
    drawLine(x-7, y, x-7, y+16,
             fill='lightBlue', lineWidth=3)

    drawLine(x-10, y, x-17, y+10,
             fill='blue', lineWidth=5)
    drawLine(x+10, y, x+17, y+10,
             fill='blue', lineWidth=5)

    drawCircle(x, y-14, 11,
               fill='peachPuff', border='black')

    drawCircle(x-4, y-15, 2, fill='black')
    drawCircle(x+4, y-15, 2, fill='black')

    # Cosmetic hat is drawn above the character's head.
    hat = app.equippedHat
    if hat == 'Santa Hat':
        drawPolygon(x-12, y-22, x+12, y-22,
                    x+7, y-42, x-5, y-42,
                    fill='crimson', border='darkRed')
        drawCircle(x, y-42, 5, fill='white')
        drawOval(x, y-22, 28, 7, fill='white',
                 border='lightGray')
    elif hat == 'Elf Hat':
        drawPolygon(x-12, y-22, x+12, y-22,
                    x+3, y-48, x-8, y-37,
                    fill='forestGreen', border='darkGreen')
        drawCircle(x+3, y-48, 4, fill='gold')
    elif hat == 'Reindeer Antlers':
        drawLine(x-7, y-24, x-13, y-39,
                 fill='saddleBrown', lineWidth=4)
        drawLine(x-13, y-39, x-19, y-44,
                 fill='saddleBrown', lineWidth=3)
        drawLine(x-13, y-39, x-10, y-48,
                 fill='saddleBrown', lineWidth=3)
        drawLine(x+7, y-24, x+13, y-39,
                 fill='saddleBrown', lineWidth=4)
        drawLine(x+13, y-39, x+19, y-44,
                 fill='saddleBrown', lineWidth=3)
        drawLine(x+13, y-39, x+10, y-48,
                 fill='saddleBrown', lineWidth=3)
        drawCircle(x, y-26, 5, fill='crimson')
    elif hat == 'Snowman Hat':
        drawRect(x-12, y-37, 24, 15, fill='black')
        drawRect(x-16, y-23, 32, 5, fill='black')
        drawRect(x-12, y-30, 24, 4, fill='crimson')
    elif hat == 'Golden Crown':
        drawPolygon(x-14, y-23, x-12, y-39,
                    x-4, y-30, x, y-43,
                    x+5, y-30, x+13, y-39,
                    x+14, y-23, fill='gold',
                    border='darkOrange')
    elif hat == 'Frost Crown':
        drawPolygon(x-14, y-23, x-12, y-39,
                    x-4, y-30, x, y-45,
                    x+5, y-30, x+13, y-39,
                    x+14, y-23, fill='cyan',
                    border='blue')

    drawLabel('PLAYER', x, y+28,
              size=10, bold=True)


# SECRET PET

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
    fx = app.farmX - camX
    fy = app.farmY - camY

    drawRect(fx-110, fy-95, 220, 190,
             fill='peru', border='saddleBrown',
             borderWidth=5)

    drawRect(fx-105, fy-90, 210, 180,
             fill=None, border='saddleBrown',
             borderWidth=4)

    drawLabel('YOUR EGG FARM', fx, fy-112,
              size=17, bold=True, fill='darkGreen')

    drawLabel('PRESS E TO PLACE / HATCH',
              fx, fy+108, size=11,
              bold=True, fill='darkGreen')

    for sx, sy in app.farmSlots:
        drawCircle(sx-camX, sy-camY, 17,
                   fill='burlyWood',
                   border='saddleBrown')

    for egg in app.farmEggs:
        x = egg[0] - camX
        y = egg[1] - camY

        eggType = egg[3] if len(egg) > 3 else 0
        if app.currentWorld in (2, 3):
            eggInfo = (app.world2EggTypes if app.currentWorld == 2
                       else app.world3EggTypes)[eggType]
            eggFill = eggInfo[1]
            eggBorder = eggInfo[2]
        else:
            eggFill = 'white'
            eggBorder = 'gray'

        if egg[2] >= app.hatchTime:
            drawOvalBox(x-13, y-17, 26, 34,
                     fill=eggFill, border='gold',
                     borderWidth=3)
            drawLabel('READY!', x, y-27,
                      size=10, bold=True,
                      fill='darkGreen')
        else:
            drawOvalBox(x-13, y-17, 26, 34,
                     fill=eggFill, border=eggBorder,
                     borderWidth=2)
            if app.currentWorld == 2:
                drawCircle(x, y-4, 3, fill='white')

            remaining = (app.hatchTime-egg[2]+29)//30
            drawLabel(str(remaining) + 's',
                      x, y-27, size=11,
                      bold=True)


# TREASURE CHESTS

def drawChests(app, camX, camY):
    for chest in app.chests:
        x = chest[0] - camX
        y = chest[1] - camY

        if chest[2]:
            drawRect(x-14, y-8, 28, 17,
                     fill='gray', border='black')
            drawLabel('EMPTY', x, y-18,
                      size=8, bold=True)
        else:
            drawRect(x-15, y-10, 30, 20,
                     fill='saddleBrown',
                     border='black', borderWidth=2)
            drawRect(x-15, y-13, 30, 8,
                     fill='gold', border='black')
            drawRect(x-3, y-10, 6, 10,
                     fill='yellow', border='black')
            drawLabel('CHEST', x, y-24,
                      size=9, bold=True, fill='gold')


# NPCS AND BOSS

def drawNPCs(app, camX, camY):
    for npc in app.npcs:
        x = npc[0] - camX
        y = npc[1] - camY

        drawCircle(x, y-12, 11,
                   fill='peachPuff', border='black')
        drawRect(x-9, y-2, 18, 22,
                 fill='darkOrange', border='black')
        drawLabel(npc[2], x, y-35,
                  size=10, bold=True, fill='black')
        drawLabel('E', x, y+29,
                  size=10, bold=True)


def drawBoss(app, camX, camY):
    if app.bossDefeated:
        drawLabel(('SANTA GUARDIAN DEFEATED!' if app.currentWorld == 3 else 'WORLD ' + str(app.currentWorld) + ' BOSS DEFEATED!'),
                  app.bossX-camX, app.bossY-camY,
                  size=12, bold=True, fill='gold')
        return

    x = app.bossX - camX
    y = app.bossY - camY

    if app.currentWorld == 3:
        drawCircle(x, y, 39, fill='white',
                   border='lightBlue', borderWidth=4)
        drawCircle(x-12, y-8, 6, fill='black')
        drawCircle(x+12, y-8, 6, fill='black')
        drawLine(x-10, y+8, x+10, y+8,
                 fill='crimson', lineWidth=4)
        drawPolygon(x-25, y-25, x-18, y-43,
                    x-8, y-27, x, y-47,
                    x+8, y-27, x+20, y-43,
                    x+25, y-25, fill='crimson', border='gold')
        bossTitle = 'SANTA GUARDIAN'
    else:
        drawCircle(x, y, 32, fill='purple',
                   border='black', borderWidth=3)
        drawCircle(x-11, y-7, 6, fill='red')
        drawCircle(x+11, y-7, 6, fill='red')
        drawOval(x-12, y+8, 24, 8, fill='black')
        bossTitle = 'WORLD 1 BOSS' if app.currentWorld == 1 else 'WORLD 2 TITAN'
    drawLabel(bossTitle, x, y-48,
              size=14, bold=True, fill='red' if app.currentWorld == 1 else 'purple')

    maxHealth = 5 if app.currentWorld == 1 else (8 if app.currentWorld == 2 else 12)
    drawRect(x-30, y+40, 60, 9,
             fill='darkRed', border='black')
    drawRect(x-30, y+40,
             60*app.bossHealth/maxHealth, 9,
             fill='limeGreen')

    drawLabel('PRESS G TO CHALLENGE',
              x, y+61, size=9, bold=True)


# BIOMES

def drawBiomes(app, camX, camY):
    if app.currentWorld == 2:
        # World 2: a mysterious, glowing Starfall Realm.
        drawRect(0-camX, 0-camY, 2000, 2000, fill='midnightBlue')
        drawRect(0-camX, 0-camY, 2000, 800, fill='darkSlateBlue')
        drawRect(0-camX, 800-camY, 2000, 400, fill='darkMagenta')
        drawRect(0-camX, 1200-camY, 2000, 800, fill='darkSlateGray')
        drawLabel('STARFALL REALM', 1000-camX, 90-camY,
                  size=25, bold=True, fill='white')
        # Glowing crystal formations across the new world.
        for x in range(120, 1950, 260):
            for y in range(180, 1900, 310):
                if abs(x-1000) < 260 and abs(y-1000) < 220:
                    continue
                drawPolygon(x-camX, y-camY-34,
                            x-camX-22, y-camY+18,
                            x-camX+22, y-camY+18,
                            fill='cyan', border='deepSkyBlue')
                drawPolygon(x-camX, y-camY-22,
                            x-camX-8, y-camY+12,
                            x-camX+8, y-camY+12,
                            fill='lightCyan')
        drawLabel('NEBULA PLAINS', 450-camX, 300-camY,
                  size=18, bold=True, fill='plum')
        drawLabel('SHADOW LANDS', 450-camX, 1500-camY,
                  size=18, bold=True, fill='lightBlue')
        drawLabel('CRYSTAL WASTES', 1550-camX, 1500-camY,
                  size=18, bold=True, fill='cyan')
        return
    if app.currentWorld == 3:
        drawRect(-camX, -camY, 2000, 2000, fill='aliceBlue')
        drawRect(-camX, 0-camY, 2000, 2000, fill='snow')
        drawRect(-camX, 760-camY, 2000, 95, fill='lightBlue')
        drawRect(-camX, 790-camY, 2000, 30, fill='white')
        drawLabel('CHRISTMAS WONDERLAND', 1000-camX, 90-camY,
                  size=27, bold=True, fill='crimson')
        drawLabel('NORTH POLE VILLAGE', 450-camX, 300-camY,
                  size=19, bold=True, fill='darkGreen')
        drawLabel('FROSTY FOREST', 450-camX, 1500-camY,
                  size=19, bold=True, fill='blue')
        drawLabel('CANDY CANE CANYON', 1550-camX, 1500-camY,
                  size=19, bold=True, fill='crimson')
        # Snowy pines and festive lights.
        for tx in range(130, 1900, 250):
            for ty in range(170, 1900, 300):
                if abs(ty-800) < 100 or (abs(tx-1000) < 240 and abs(ty-1000) < 180):
                    continue
                x, y = tx-camX, ty-camY
                drawRect(x-5, y-3, 10, 38, fill='saddleBrown')
                drawPolygon(x, y-55, x-31, y-8, x+31, y-8,
                            fill='forestGreen', border='darkGreen')
                drawPolygon(x, y-38, x-25, y+7, x+25, y+7,
                            fill='green', border='darkGreen')
                drawCircle(x-13, y-16, 4, fill='red')
                drawCircle(x+12, y-23, 4, fill='gold')
                drawCircle(x, y-39, 4, fill='cyan')
                drawCircle(x-19, y-1, 3, fill='white')
        # Little decorated gift boxes around the village.
        for gx, gy in [(350, 350), (550, 400), (1450, 350),
                       (1650, 500), (350, 1550), (1650, 1650)]:
            x, y = gx-camX, gy-camY
            drawRect(x-13, y-10, 26, 20, fill='crimson',
                     border='darkRed', borderWidth=2)
            drawRect(x-3, y-10, 6, 20, fill='gold')
            drawRect(x-13, y-3, 26, 5, fill='gold')
            drawCircle(x, y-12, 5, fill='gold')
        return
    drawRect(1200-camX, 0-camY,
             800, 800, fill='wheat')

    drawLabel('DESERT',
              1600-camX, 100-camY,
              size=22, bold=True, fill='saddleBrown')

    for x in range(1300, 1950, 180):
        drawRect(x-camX-5, 350-camY,
                 10, 35, fill='saddleBrown')
        drawOval(x-camX-25, 325-camY,
                 50, 35, fill='darkGreen')

    drawRect(0-camX, 1100-camY,
             800, 900, fill='lightCyan')

    drawLabel('SNOW FOREST',
              400-camX, 1180-camY,
              size=22, bold=True, fill='blue')

    for x in range(100, 750, 160):
        for y in range(1300, 1950, 180):
            drawLine(x-camX, y-camY,
                     x-camX, y+25-camY,
                     fill='saddleBrown', lineWidth=6)
            drawCircle(x-camX, y-8-camY,
                       20, fill='white',
                       border='lightBlue')

    drawRect(1200-camX, 1100-camY,
             800, 900, fill='lavender')

    drawLabel('CRYSTAL VALLEY',
              1600-camX, 1180-camY,
              size=22, bold=True, fill='purple')

    for x in range(1300, 1950, 150):
        for y in range(1300, 1950, 170):
            drawPolygon(
                x-camX, y-camY-25,
                x-camX-17, y-camY+15,
                x-camX+17, y-camY+15,
                fill='cyan', border='blue'
            )


# WORLD

def drawWorld(app, camX, camY):
    groundColor = ('lightGreen' if app.currentWorld == 1 else ('midnightBlue' if app.currentWorld == 2 else 'snow'))
    drawRect(0, 0, 400, 400, fill=groundColor)

    drawBiomes(app, camX, camY)

    drawLine(-camX, 800-camY,
             2000-camX, 800-camY,
             fill='tan', lineWidth=65)

    drawLine(1000-camX, -camY,
             1000-camX, 2000-camY,
             fill='tan', lineWidth=65)

    drawLine(250-camX, 450-camY,
             250-camX, 600-camY,
             fill='tan', lineWidth=35)

    lakeColor = ('lightBlue' if app.currentWorld == 1 else ('darkViolet' if app.currentWorld == 2 else 'aliceBlue'))
    lakeBorder = ('blue' if app.currentWorld == 1 else ('cyan' if app.currentWorld == 2 else 'white'))
    drawOval(1000-camX, 1000-camY,
             420, 300, fill=lakeColor,
             border=lakeBorder, borderWidth=6)

    for tx in range(100, 1900, 220):
        for ty in range(100, 1900, 220):
            if abs(ty-800) < 65:
                continue
            if abs(tx-1000) < 65:
                continue
            if abs(tx-250) < 140 and abs(ty-450) < 120:
                continue
            if abs(tx-1650) < 150 and abs(ty-1400) < 120:
                continue
            if abs(tx-1000) < 230 and abs(ty-1000) < 160:
                continue
            if abs(tx-250) < 150 and abs(ty-600) < 130:
                continue
            if tx >= 1200 and ty < 800:
                continue
            if tx < 800 and ty >= 1100:
                continue
            if tx >= 1200 and ty >= 1100:
                continue

            x = tx-camX
            y = ty-camY

            if app.currentWorld == 3:
                drawOvalBox(x-25, y+18, 50, 12,
                            fill='gray', opacity=30)
                drawRect(x-5, y-1, 10, 29,
                         fill='saddleBrown', border='darkRed')
                drawPolygon(x, y-53, x-27, y-8, x+27, y-8,
                            fill='forestGreen', border='darkGreen',
                            borderWidth=2)
                drawPolygon(x, y-34, x-22, y+7, x+22, y+7,
                            fill='green', border='darkGreen')
                drawCircle(x-12, y-18, 4, fill='crimson')
                drawCircle(x+12, y-24, 4, fill='gold')
                drawCircle(x, y-39, 4, fill='cyan')
                drawPolygon(x-5, y-51, x+5, y-51,
                            x, y-61, fill='gold')
            elif app.currentWorld == 2:
                # Starfall trees: crystal trunks and glowing cosmic crowns.
                drawOvalBox(x-25, y+18, 50, 12,
                            fill='black', opacity=35)
                drawPolygon(x-7, y+20, x-5, y-15,
                            x+5, y-15, x+9, y+20,
                            fill='darkSlateBlue', border='cyan',
                            borderWidth=2)
                drawPolygon(x-5, y-12, x-2, y-39,
                            x+3, y-39, x+6, y-12,
                            fill='darkViolet', border='plum')
                drawCircle(x, y-35, 25, fill='darkSlateBlue',
                           border='mediumPurple', borderWidth=3)
                drawCircle(x-13, y-43, 13, fill='indigo',
                           border='plum', borderWidth=2)
                drawCircle(x+13, y-43, 13, fill='darkViolet',
                           border='cyan', borderWidth=2)
                drawCircle(x, y-55, 12, fill='royalBlue',
                           border='lightCyan', borderWidth=2)
                drawCircle(x-7, y-48, 3, fill='white')
                drawCircle(x+9, y-39, 3, fill='cyan')
                drawCircle(x, y-62, 3, fill='gold')
            else:
                # World 1's leafy trees.
                drawOvalBox(x-23, y+17, 46, 11,
                            fill='darkSlateGray', opacity=28)
                drawPolygon(x-7, y-5, x+5, y-5,
                            x+11, y+28, x-1, y+28,
                            fill='saddleBrown', border='black',
                            borderWidth=1)
                drawPolygon(x-7, y-5, x-1, y-5,
                            x-1, y+28, x-7, y+28,
                            fill='peru')
                drawLine(x+2, y+2, x+5, y+22,
                         fill='sienna', lineWidth=2)
                drawLine(x-4, y+5, x-3, y+19,
                         fill='burlyWood', lineWidth=1)
                drawOvalBox(x-25, y-25, 50, 39, fill='darkGreen')
                drawOvalBox(x-21, y-37, 42, 38,
                            fill='forestGreen',
                            border='darkGreen', borderWidth=2)
                drawOvalBox(x-17, y-29, 33, 27, fill='green')
                drawOvalBox(x-13, y-42, 25, 25, fill='seagreen')
                drawOvalBox(x-10, y-38, 11, 9, fill='limeGreen')
                drawOvalBox(x+5, y-30, 10, 8, fill='limeGreen')
                drawOvalBox(x-19, y-17, 12, 8,
                            fill='darkOliveGreen')
                drawCircle(x-5, y-24, 2, fill='paleGreen')
                drawCircle(x+12, y-19, 2, fill='paleGreen')
                drawCircle(x-15, y-34, 2, fill='paleGreen')

    drawFarm(app, camX, camY)
    drawWorldEggs(app, camX, camY)
    drawSecretEgg(app, camX, camY)
    drawEganBurger(app, camX, camY)
    drawGarretCage(app, camX, camY)
    drawChests(app, camX, camY)
    drawNPCs(app, camX, camY)
    drawBoss(app, camX, camY)

    drawLabel('LAKE' if app.currentWorld == 1 else ('VOID POOL' if app.currentWorld == 2 else 'FROZEN LAKE'),
              1000-camX, 1000-camY,
              size=18, bold=True,
              fill='darkBlue' if app.currentWorld == 1 else 'white')

    if app.currentWorld == 3:
        bx, by = app.baseX-camX, app.baseY-camY
        drawRect(bx-62, by-35, 124, 80, fill='crimson',
                 border='darkRed', borderWidth=4)
        drawPolygon(bx-70, by-35, bx, by-82, bx+70, by-35,
                    fill='forestGreen', border='gold', borderWidth=3)
        drawRect(bx-13, by+5, 26, 40, fill='saddleBrown',
                 border='gold')
        drawRect(bx-48, by-20, 22, 22, fill='lightBlue',
                 border='white', borderWidth=2)
        drawRect(bx+26, by-20, 22, 22, fill='lightBlue',
                 border='white', borderWidth=2)
        drawLabel("SANTA'S WORKSHOP", bx, by-91,
                  size=14, bold=True, fill='crimson')
        drawLabel('EGGS: ' + str(app.eggs), bx, by+24,
                  size=11, bold=True, fill='white')
    elif app.currentWorld == 2:
        # World 2 home base: a glowing Starfall crystal fortress.
        bx = app.baseX-camX
        by = app.baseY-camY
        drawPolygon(bx-70, by+43, bx+70, by+43,
                    bx+82, by+58, bx-58, by+58,
                    fill='midnightBlue', border='cyan',
                    borderWidth=3)
        drawRect(bx-58, by-35, 116, 78,
                 fill='darkSlateBlue', border='cyan',
                 borderWidth=3)
        drawPolygon(bx-58, by-35, bx, by-67,
                    bx+58, by-35, fill='indigo',
                    border='plum', borderWidth=3)
        drawPolygon(bx-12, by+42, bx-12, by-5,
                    bx, by-22, bx+12, by-5,
                    bx+12, by+42, fill='darkViolet',
                    border='lightCyan', borderWidth=2)
        drawCircle(bx, by-39, 8, fill='cyan',
                   border='white', borderWidth=2)
        drawLine(bx-45, by-20, bx-45, by+20,
                 fill='mediumPurple', lineWidth=5)
        drawLine(bx+45, by-20, bx+45, by+20,
                 fill='mediumPurple', lineWidth=5)
        drawLabel('STARFALL BASE', bx, by-78,
                  size=15, bold=True, fill='cyan')
        drawLabel('STAR EGGS: ' + str(app.eggs),
                  bx, by+20, size=11, bold=True,
                  fill='white')
    else:
        drawPolygon(app.baseX-camX-55, app.baseY-camY+40,
                    app.baseX-camX+55, app.baseY-camY+40,
                    app.baseX-camX+65, app.baseY-camY+53,
                    app.baseX-camX-45, app.baseY-camY+53,
                    fill='sienna', border='black')
        drawRect(app.baseX-camX-55,
                 app.baseY-camY-40,
                 110, 80, fill='sandyBrown',
                 border='black', borderWidth=3)
        drawLine(app.baseX-camX-45, app.baseY-camY-30,
                 app.baseX-camX-45, app.baseY-camY+25,
                 fill='wheat', lineWidth=5)
        drawLabel('YOUR BASE',
                  app.baseX-camX, app.baseY-camY,
                  size=14, bold=True)
        drawLabel('EGGS: ' + str(app.eggs),
                  app.baseX-camX, app.baseY-camY+18,
                  size=11, bold=True)

    drawPolygon(app.enemyBaseX-camX-65,
                app.enemyBaseY-camY+45,
                app.enemyBaseX-camX+65,
                app.enemyBaseY-camY+45,
                app.enemyBaseX-camX+78,
                app.enemyBaseY-camY+59,
                app.enemyBaseX-camX-52,
                app.enemyBaseY-camY+59,
                fill='fireBrick', border='black')
    drawRect(app.enemyBaseX-camX-65,
             app.enemyBaseY-camY-45,
             130, 90, fill='salmon',
             border='black', borderWidth=3)

    drawLabel('ENEMY BASE',
              app.enemyBaseX-camX,
              app.enemyBaseY-camY-15,
              size=14, bold=True)

    drawLabel('EGGS: ' + str(app.enemyEggs),
              app.enemyBaseX-camX,
              app.enemyBaseY-camY+12,
              size=12, bold=True)

    # A single portal cycles through unlocked worlds.
    portalX = 370
    portalY = 450
    if app.currentWorld == 1 and app.world2Unlocked:
        portalColor, portalBorder, portalText = 'purple', 'cyan', 'WORLD 2'
    elif app.currentWorld == 2 and app.world3Unlocked:
        portalColor, portalBorder, portalText = 'crimson', 'gold', 'WORLD 3'
    elif app.currentWorld == 2:
        portalColor, portalBorder, portalText = 'purple', 'cyan', 'WORLD 1'
    elif app.currentWorld == 3:
        portalColor, portalBorder, portalText = 'lightBlue', 'white', 'WORLD 1'
    else:
        portalColor, portalBorder, portalText = None, None, ''

    if portalColor is not None:
        drawOval(portalX-camX, portalY-camY, 58, 76,
                 fill=portalColor, border=portalBorder, borderWidth=5)
        drawOval(portalX-camX, portalY-camY, 34, 54,
                 fill='darkBlue', border='white', borderWidth=2)
        drawLabel(portalText, portalX-camX, portalY-camY-53,
                  size=10, bold=True, fill='white')
        drawLabel('PRESS E', portalX-camX, portalY-camY+53,
                  size=9, bold=True, fill='white')


    drawRect(-camX, -camY,
             app.worldWidth, app.worldHeight,
             fill=None, border='darkGreen',
             borderWidth=8)


# PET SKINS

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
    drawRect(10, 12, 380, 376,
             fill='white', border='darkGreen',
             borderWidth=4)

    drawRect(14, 16, 372, 42, fill='darkGreen')

    drawLabel('YOUR PET INVENTORY',
              200, 37, size=20,
              bold=True, fill='white')

    drawLabel('Pets owned: ' + str(len(app.petInventory)),
              200, 72, size=12, bold=True)

    drawLabel('Total pet income: +' +
              str(app.petBonus) + ' coins/sec',
              200, 88, size=11, bold=True,
              fill='darkGreen')

    rarityColors = {
        'Common': 'gray',
        'Uncommon': 'green',
        'Rare': 'blue',
        'Epic': 'purple',
        'Legendary': 'orange',
        'Mythical': 'red'
    }

    if len(app.petInventory) == 0:
        drawLabel('You do not have any pets yet!',
                  200, 190, size=15, bold=True)
        drawLabel('Hatch eggs at your farm to get pets.',
                  200, 215, size=11)
    else:
        start = app.inventoryScroll
        end = min(len(app.petInventory), start + 18)

        for i in range(start, end):
            pet = app.petInventory[i]
            column = (i-start) % 2
            row = (i-start) // 2

            x = 105 if column == 0 else 295
            y = 115 + row*28

            drawRect(x-85, y-11, 170, 24,
                     fill='lightGray',
                     border=rarityColors.get(pet[1], 'black'))

            drawCircle(x-73, y, 7, fill=pet[3],
                       border='black')

            drawLabel(pet[0], x-25, y-4,
                      size=9, bold=True)

            drawLabel('+' + str(pet[2]) + '/s',
                      x+55, y+5, size=8,
                      bold=True, fill='darkGreen')

            drawLabel(pet[4], x-25, y+6,
                      size=7, fill='purple')

    drawLabel('UP/DOWN: Scroll through pets',
              200, 365, size=9, bold=True)

    drawLabel('Press F to close inventory',
              200, 380, size=10, bold=True)


# PET INDEX

def drawPetIndex(app):
    drawRect(10, 15, 380, 370,
             fill='white', border='darkGreen',
             borderWidth=4)

    drawRect(14, 19, 372, 40, fill='darkGreen')

    drawLabel('PET COLLECTION INDEX',
              200, 39, size=20,
              bold=True, fill='white')

    discovered = 0
    for name in app.petCollection:
        if app.petCollection[name] > 0:
            discovered += 1

    drawLabel('Discovered: ' + str(discovered) + ' / ' + str(len(app.petData)),
              200, 70, size=12, bold=True)

    rarityColors = {
        'Common': 'gray',
        'Uncommon': 'green',
        'Rare': 'blue',
        'Epic': 'purple',
        'Legendary': 'orange',
        'Mythical': 'red'
    }

    for i in range(len(app.petData)):
        pet = app.petData[i]
        name = pet[0]
        rarity = pet[1]
        count = app.petCollection[name]

        displayName = name if count > 0 else '???'

        column = i // 20
        row = i % 20

        x = 105 if column == 0 else 295
        y = 91 + row * 12

        drawCircle(x-82, y, 4,
                   fill=rarityColors[rarity])

        drawLabel(displayName + ' x' + str(count),
                  x, y, size=8,
                  bold=(count > 0))

    if app.arloFound:
        drawLabel("ARLO'S SON - SECRET GOD",
                  200, 337, size=10,
                  bold=True, fill='purple')
    else:
        drawLabel('??? - SECRET GOD',
                  200, 337, size=10,
                  bold=True, fill='purple')

    if app.eliFound:
        drawLabel('ELI - SECRET GOD (WORLD 2)',
                  200, 350, size=10,
                  bold=True, fill='blue')
    else:
        drawLabel('??? - SECRET GOD (WORLD 2)',
                  200, 350, size=10,
                  bold=True, fill='blue')

    drawLabel('GRAY Common | GREEN Uncommon | BLUE Rare',
              200, 365, size=8)

    drawLabel('PURPLE Epic | ORANGE Legendary | RED Mythical',
              200, 378, size=8)


# HUD

def drawHUD(app):
    drawRect(0, 0, 400, 38, fill='darkGreen')

    drawLabel('STEAL AN EGG', 200, 11,
              size=16, bold=True, fill='white')

    drawLabel(('STAR EGGS: ' if app.currentWorld == 2 else ('SNOW EGGS: ' if app.currentWorld == 3 else 'EGGS: ')) + str(app.eggs),
              90, 29, size=10, bold=True, fill='white')

    drawLabel('COINS: ' + str(app.coins),
              290, 29, size=10, bold=True, fill='gold')

    drawRect(5, 44, 105, 42,
             fill='white', border='black')

    drawLabel('INCOME', 57, 53,
              size=9, bold=True)

    drawLabel('+' + str(app.eggRate) + ' eggs/s',
              57, 66, size=8)

    drawLabel('+' + str(app.coinRate + app.petBonus) + ' coins/s',
              57, 78, size=8)

    readyCount = 0
    for egg in app.farmEggs:
        if egg[2] >= app.hatchTime:
            readyCount += 1

    drawRect(115, 44, 85, 42,
             fill='lightYellow', border='gold')

    drawLabel('FARM', 157, 53,
              size=9, bold=True)

    drawLabel(str(len(app.farmEggs)) + ' eggs',
              157, 66, size=8)

    drawLabel(str(readyCount) + ' ready',
              157, 78, size=8)

    drawRect(205, 44, 105, 42,
             fill='white', border='black')

    drawLabel('LOCATION', 257, 53,
              size=9, bold=True)

    drawLabel(str(int(app.playerX)) + ', ' +
              str(int(app.playerY)),
              257, 69, size=9)

    drawLabel('LAST: ' + app.lastRarity,
              315, 53, size=8, bold=True)

    drawLabel(app.lastVariant,
              315, 66, size=8)

    drawLabel(app.message, 200, 101,
              size=9, bold=True, fill='black')

    if app.showControls:
        drawRect(5, 375, 390, 20,
                 fill='white', border='black')

        drawLabel('WASD MOVE | E INTERACT | G BOSS',
                  200, 381, size=8, bold=True)

        drawLabel('B SHOP | I INDEX | F PETS | C HATS',
                  200, 390, size=8, bold=True)


# SHOP

def drawShop(app):
    drawRect(15, 20, 370, 370,
             fill='lightYellow',
             border='darkGreen', borderWidth=4)

    drawLabel('EGG SHOP', 200, 43,
              size=25, bold=True, fill='darkGreen')

    drawLabel('Your coins: ' + str(app.coins),
              200, 65, size=14, bold=True)

    items = [
        ['EGG FARM (+1 egg/sec)', app.farmCost],
        ['GOLDEN FARM (+5 eggs/sec)', app.goldenCost],
        ['BETTER COLLECTOR', app.clickCost],
        ['SHIELD', app.shieldCost],
        ['LUCKY CHARM', app.luckCost]
    ]

    colors = [
        'lightBlue', 'gold', 'lightGreen',
        'plum', 'lavender'
    ]

    for i in range(5):
        y = 80 + i*55

        drawRect(30, y, 340, 48,
                 fill=colors[i], border='black')

        drawLabel(items[i][0],
                  145, y+13, size=12, bold=True)

        drawLabel('Cost: ' + str(items[i][1]),
                  120, y+32, size=10)

        drawLabel('BUY', 325, y+23,
                  size=15, bold=True)

    drawLabel('Shields: ' + str(app.shields) +
              ' | Luck: ' + str(app.luckLevel),
              200, 350, size=11, bold=True)

    drawLabel('Pity: Rare at 20 | Epic at 60 | Legendary at 150',
              200, 367, size=8, bold=True)

    drawLabel('Press B to close',
              200, 380, size=10)


# HAT COLLECTION MENU

def drawHatMenu(app):
    drawRect(15, 20, 370, 370, fill='lightBlue',
             border='darkBlue', borderWidth=4)
    drawRect(19, 24, 362, 42, fill='darkBlue')
    drawLabel('HAT COLLECTION', 200, 45,
              size=22, bold=True, fill='white')
    drawLabel('Coins: ' + str(app.coins) +
              ' | Equipped: ' + app.equippedHat,
              200, 77, size=11, bold=True)
    for i in range(len(app.hats)):
        hat = app.hats[i]
        y = 96 + i*42
        owned = hat[2]
        drawRect(32, y, 336, 36,
                 fill='white' if owned else 'lightGray',
                 border='gold' if hat[0] == app.equippedHat else 'gray',
                 borderWidth=2)
        drawLabel(hat[0], 125, y+18, size=12, bold=True)
        if hat[0] == app.equippedHat:
            status = 'EQUIPPED'
        elif owned:
            status = 'EQUIP'
        else:
            status = 'BUY ' + str(hat[1])
        drawLabel(status, 290, y+18, size=11, bold=True,
                  fill='darkGreen' if owned else 'darkRed')
    drawLabel('Click a hat to buy or equip it. Press C to close.',
              200, 365, size=9, bold=True)


# DRAW EVERYTHING

def redrawAll(app):
    if not app.started:
        drawRect(0, 0, 400, 400, fill='midnightBlue')
        drawRect(12, 12, 376, 376, fill='darkGreen',
                 border='gold', borderWidth=4)
        drawLabel('HATCH AND RUN', 200, 92, size=29,
                  bold=True, fill='white')
        drawLabel('OPEN WORLD EDITION ULTRA DELUXE', 200, 128,
                  size=15, bold=True, fill='gold')
        drawLabel('Explore three worlds â€¢ Hatch pets â€¢ Find secrets',
                  200, 178, size=11, fill='white')
        drawLabel('Your adventure has no final victory screen!',
                  200, 204, size=10, fill='lightGreen')

        # Play button
        drawRect(70, 245, 260, 58, fill='gold',
                 border='white', borderWidth=3)
        drawLabel('PRESS RETURN TO PLAY', 200, 274, size=18,
                  bold=True, fill='midnightBlue')

        drawLabel('Play Hatch and Run Open World Edition Ultra Deluxe',
                  200, 333, size=11, bold=True, fill='white')
        drawLabel('WASD / Arrows to move', 200, 358,
                  size=10, fill='lightGray')
        return

    camX = max(0, min(app.worldWidth-400,
                      app.playerX-200))
    camY = max(0, min(app.worldHeight-400,
                      app.playerY-200))

    drawWorld(app, camX, camY)
    worldName = ['WORLD 1', 'WORLD 2', 'CHRISTMAS WORLD'][app.currentWorld-1]
    drawLabel(worldName, 200, 12, size=13, bold=True,
              fill='white' if app.currentWorld == 2 else
              ('crimson' if app.currentWorld == 3 else 'darkGreen'))

    screenX = app.playerX-camX
    screenY = app.playerY-camY

    drawPlayer(app, screenX, screenY)
    drawPets(app, screenX, screenY)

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
        drawRect(30, 140, 340, 110,
                 fill='yellow', border='black',
                 borderWidth=3)

        drawLabel(app.message, 200, 170,
                  size=20, bold=True)
        drawLabel('You are the Egg Millionaire!',
                  200, 205, size=13, bold=True)


# PET HATCHING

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

    drawLabel('GARRET', x, y-75, size=17, bold=True, fill='white')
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
        if 70 <= x <= 330 and 245 <= y <= 303:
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
    runApp(width=400, height=400)


main()
