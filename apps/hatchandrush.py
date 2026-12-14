from scs import *
import random


def onAppStart(app):
    app.worldWidth = 2000
    app.worldHeight = 2000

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

    for pet in app.petData:
        app.petCollection[pet[0]] = 0

    app.indexOpen = False

    app.secretEgg = None
    app.secretEggTimer = 0
    app.arloFound = False
    app.arloIncome = 10000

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

    app.shopOpen = False
    app.showControls = True
    app.showHUD = True

    app.message = 'Explore the world and find eggs!'
    app.gameOver = False
    app.tick = 0
    app.stepsPerSecond = 30


def distance(x1, y1, x2, y2):
    return ((x1-x2)**2 + (y1-y2)**2)**0.5


# PLAYER

def drawPlayer(app, x, y):
    drawLine(x-6, y+12, x-8, y+21,
             fill='black', lineWidth=5)
    drawLine(x+6, y+12, x+8, y+21,
             fill='black', lineWidth=5)

    drawRect(x-11, y-3, 22, 22,
             fill='blue', border='black')

    drawLine(x-10, y, x-17, y+10,
             fill='blue', lineWidth=5)
    drawLine(x+10, y, x+17, y+10,
             fill='blue', lineWidth=5)

    drawCircle(x, y-14, 11,
               fill='peachPuff', border='black')

    drawCircle(x-4, y-15, 2, fill='black')
    drawCircle(x+4, y-15, 2, fill='black') 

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
    drawLabel('ARLO’S SON', x, y+43,
              size=13, bold=True, fill='gold')
    drawLabel('PRESS E', x, y+62,
              size=11, bold=True)


# WORLD EGGS

def drawWorldEggs(app, camX, camY):
    for egg in app.worldEggs:
        x = egg[0] - camX
        y = egg[1] - camY

        drawOval(x-9, y-12, 18, 24,
                 fill='white', border='gray',
                 borderWidth=2)

        drawOval(x-4, y-7, 5, 7,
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

        if egg[2] >= app.hatchTime:
            drawOval(x-13, y-17, 26, 34,
                     fill='gold', border='orange',
                     borderWidth=2)
            drawLabel('READY!', x, y-27,
                      size=10, bold=True,
                      fill='darkGreen')
        else:
            drawOval(x-13, y-17, 26, 34,
                     fill='white', border='gray',
                     borderWidth=2)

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
        drawLabel('BOSS DEFEATED!',
                  app.bossX-camX, app.bossY-camY,
                  size=14, bold=True, fill='gold')
        return

    x = app.bossX - camX
    y = app.bossY - camY

    drawCircle(x, y, 32, fill='purple',
               border='black', borderWidth=3)
    drawCircle(x-11, y-7, 6, fill='red')
    drawCircle(x+11, y-7, 6, fill='red')
    drawOval(x-12, y+8, 24, 8, fill='black')

    drawLabel('WORLD 1 BOSS', x, y-48,
              size=14, bold=True, fill='red')

    drawRect(x-30, y+40, 60, 9,
             fill='darkRed', border='black')
    drawRect(x-30, y+40,
             60*app.bossHealth/5, 9,
             fill='limeGreen')

    drawLabel('PRESS G TO CHALLENGE',
              x, y+61, size=9, bold=True)


# BIOMES

def drawBiomes(app, camX, camY):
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
    drawRect(0, 0, 400, 400, fill='lightGreen')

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

    drawOval(1000-camX, 1000-camY,
             420, 300, fill='lightBlue',
             border='blue', borderWidth=6)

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

            drawRect(x-5, y, 10, 25, fill='saddleBrown')
            drawCircle(x, y-10, 22,
                       fill='forestGreen',
                       border='darkGreen')

    drawFarm(app, camX, camY)
    drawWorldEggs(app, camX, camY)
    drawSecretEgg(app, camX, camY)
    drawChests(app, camX, camY)
    drawNPCs(app, camX, camY)
    drawBoss(app, camX, camY)

    drawLabel('LAKE',
              1000-camX, 1000-camY,
              size=18, bold=True,
              fill='darkBlue')

    drawRect(app.baseX-camX-55,
             app.baseY-camY-40,
             110, 80, fill='sandyBrown',
             border='black', borderWidth=3)

    drawLabel('YOUR BASE',
              app.baseX-camX, app.baseY-camY,
              size=14, bold=True)

    drawLabel('EGGS: ' + str(app.eggs),
              app.baseX-camX, app.baseY-camY+18,
              size=11, bold=True)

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

    drawRect(-camX, -camY,
             app.worldWidth, app.worldHeight,
             fill=None, border='darkGreen',
             borderWidth=8)


# PET SKINS

def drawPetSkin(pet, x, y):
    name = pet[0]
    rarity = pet[1]
    color = pet[3]

    drawOval(x-14, y+10, 28, 7, fill='darkGray')
    drawOval(x-10, y+6, 8, 5, fill='saddleBrown',
             border='black')
    drawOval(x+2, y+6, 8, 5, fill='saddleBrown',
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

        drawOval(x-20, y-8, 14, 15,
                 fill=wingColor, border='black',
                 rotateAngle=-25)
        drawOval(x+6, y-8, 14, 15,
                 fill=wingColor, border='black',
                 rotateAngle=25)

    if rarity == 'Mythical':
        drawCircle(x, y, 16, fill=None,
                   border='gold', borderWidth=2)

    if name in ['Fox', 'Red Panda', 'Kitsune',
                'Cosmic Kitsune', 'Celestial Fox']:
        drawOval(x-20, y+1, 16, 9,
                 fill=color, border='black',
                 rotateAngle=-30)
        drawCircle(x-24, y-1, 4, fill='white')

    elif name in ['Raccoon', 'Squirrel']:
        drawOval(x-20, y+2, 17, 8,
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

    drawOval(x-12, y-10, 24, 21,
             fill=color, border='black')
    drawOval(x-7, y+1, 14, 8,
             fill='ivory', border='darkGray')
    drawOval(x-7, y-9, 5, 3,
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

        drawOval(x-10, y-21, 7, 15,
                 fill=color, border='black',
                 rotateAngle=-15)
        drawOval(x+3, y-21, 7, 15,
                 fill=color, border='black',
                 rotateAngle=15)

        if name == 'Brown Bunny':
            drawOval(x-8, y-19, 3, 10, fill='pink')
            drawOval(x+5, y-19, 3, 10, fill='pink')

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
        drawOval(x-10, y-7, 20, 15,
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
        drawOval(x-7, y-3, 14, 13, fill='white')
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
        drawOval(x+4, y-4, 15, 8,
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
        drawOval(x-8, y-7, 7, 8, fill='black',
                 rotateAngle=-20)
        drawOval(x+1, y-7, 7, 8, fill='black',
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
        drawOval(x+2, y-19, 12, 6,
                 fill='limeGreen', rotateAngle=-30)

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
                     border=rarityColors[pet[1]])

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

    drawLabel('Discovered: ' + str(discovered) + ' / 40',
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
        drawLabel('ARLO’S SON - SECRET GOD',
                  200, 345, size=12,
                  bold=True, fill='purple')
    else:
        drawLabel('??? - SECRET GOD',
                  200, 345, size=12,
                  bold=True, fill='purple')

    drawLabel('GRAY Common | GREEN Uncommon | BLUE Rare',
              200, 365, size=8)

    drawLabel('PURPLE Epic | ORANGE Legendary | RED Mythical',
              200, 378, size=8)


# HUD

def drawHUD(app):
    drawRect(0, 0, 400, 38, fill='darkGreen')

    drawLabel('STEAL AN EGG', 200, 11,
              size=16, bold=True, fill='white')

    drawLabel('EGGS: ' + str(app.eggs),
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

        drawLabel('B SHOP | I INDEX | F INVENTORY',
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
              200, 365, size=11, bold=True)

    drawLabel('Press B to close',
              200, 380, size=10)


# DRAW EVERYTHING

def redrawAll(app):
    camX = max(0, min(app.worldWidth-400,
                      app.playerX-200))
    camY = max(0, min(app.worldHeight-400,
                      app.playerY-200))

    drawWorld(app, camX, camY)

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

    if app.gameOver:
        drawRect(30, 140, 340, 110,
                 fill='yellow', border='black',
                 borderWidth=3)

        drawLabel(app.message, 200, 170,
                  size=20, bold=True)
        drawLabel('You are the Egg Millionaire!',
                  200, 205, size=13, bold=True)


# PET HATCHING

def hatchEgg(app):
    luckBonus = min(app.luckLevel, 20)

    roll = random.randint(1, 100)
    roll = max(1, roll-luckBonus)

    if roll == 1:
        rarity = 'Mythical'
    elif roll <= 5:
        rarity = 'Legendary'
    elif roll <= 15:
        rarity = 'Epic'
    elif roll <= 30:
        rarity = 'Rare'
    elif roll <= 55:
        rarity = 'Uncommon'
    else:
        rarity = 'Common'

    possiblePets = []

    for pet in app.petData:
        if pet[1] == rarity:
            possiblePets.append(pet)

    chosenPet = random.choice(possiblePets)
    petName = chosenPet[0]
    bonus = chosenPet[2]

    variantRoll = random.randint(1, 100)

    if variantRoll <= 2:
        variant = 'Diamond'
        multiplier = 5
    elif variantRoll <= 10:
        variant = 'Rainbow'
        multiplier = 3
    elif variantRoll <= 25:
        variant = 'Golden'
        multiplier = 2
    else:
        variant = 'Normal'
        multiplier = 1

    petIncome = bonus * multiplier
    app.petBonus += petIncome

    app.petCount += 1
    app.petCollection[petName] += 1

    # STORE THE PET'S NAME, RARITY, INCOME, COLOR AND VARIANT
    app.petInventory.append([
        petName, rarity, petIncome,
        chosenPet[3], variant
    ])

    app.lastPet = petName
    app.lastRarity = rarity
    app.lastVariant = variant

    app.message = petName + '! +' + str(petIncome) + ' coins/s!'


# FARM ACTION

def useFarm(app):
    for egg in app.farmEggs[:]:
        if distance(app.playerX, app.playerY,
                    egg[0], egg[1]) <= 45:
            if egg[2] >= app.hatchTime:
                app.farmEggs.remove(egg)
                hatchEgg(app)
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
            app.farmEggs.append([sx, sy, 0])
            app.eggs -= 1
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

        app.lastPet = 'Arlo’s Son'
        app.lastRarity = 'SECRET GOD'
        app.lastVariant = 'APPLE'

        app.message = 'YOU FOUND ARLO’S SON! +10000 COINS/SEC!'
        return True

    return False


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
        app.message = 'The World Boss is already defeated!'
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

        app.coins += 5000
        app.eggs += 50

        app.message = 'BOSS DEFEATED! +5000 COINS AND 50 EGGS!'


# KEYBOARD

def onKeyPress(app, key):
    if app.gameOver:
        return

    if key == 'p':
        app.coins += 1000000
        app.message = 'CHEAT: +1,000,000 COINS!'
        return

    if key == 't':
        app.showHUD = not app.showHUD
        return

    if key == 'h':
        app.showControls = not app.showControls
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

    if app.shopOpen or app.indexOpen:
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

    if key == 'left' or key == 'a':
        app.moveX = -1
    elif key == 'right' or key == 'd':
        app.moveX = 1
    elif key == 'up' or key == 'w':
        app.moveY = -1
    elif key == 'down' or key == 's':
        app.moveY = 1

    elif key == 'e':
        if collectSecretEgg(app):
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

                    app.message = 'Found eggs! +' + str(app.clickPower) + '!'
                    collected = True
                    break

            if not collected:
                app.message = 'Nothing nearby! Explore!'

    elif key == 'g':
        challengeBoss(app)


def onKeyRelease(app, key):
    if key == 'left' or key == 'a':
        if app.moveX == -1:
            app.moveX = 0

    elif key == 'right' or key == 'd':
        if app.moveX == 1:
            app.moveX = 0

    elif key == 'up' or key == 'w':
        if app.moveY == -1:
            app.moveY = 0

    elif key == 'down' or key == 's':
        if app.moveY == 1:
            app.moveY = 0


# GAME LOOP

def onStep(app):
    if app.gameOver:
        return

    if (not app.shopOpen and not app.indexOpen
            and not app.inventoryOpen):
        dx = app.moveX
        dy = app.moveY

        if dx != 0 and dy != 0:
            dx *= 0.7071
            dy *= 0.7071

        app.playerX += dx*app.speed
        app.playerY += dy*app.speed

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

    if app.bossCooldown > 0:
        app.bossCooldown -= 1

    if app.eggs >= 1000:
        app.gameOver = True
        app.message = 'EGG MILLIONAIRE!'


# SHOP PURCHASES

def onMousePress(app, x, y):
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
            app.coins -= app.luckCost
            app.luckLevel += 1
            app.luckCost *= 2
            app.message = 'Luck upgraded!'
        else:
            app.message = 'Not enough coins!'


def main():
    runApp(width=400, height=400)


main()
