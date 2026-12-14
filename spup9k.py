import pygame
import sys
import math
import random
import time
import colorsys

pygame.init()
pygame.font.init()


DISPLAY_WIDTH = 450
DISPLAY_HEIGHT = 500

icon_img = pygame.image.load('sprites/icon.png')


font = pygame.font.Font('font/Minecraft.ttf', 20)
gameDisplay = pygame.display.set_mode((DISPLAY_WIDTH,DISPLAY_HEIGHT))
pygame.display.set_caption('Slugpup Simulator 9000')
pygame.display.set_icon(icon_img)
clock = pygame.time.Clock()


BLACK = (0,0,0)
WHITE = (255,255,255)
DARK_GRAY = (80,80,80)
GRAY = (110,110,110)
LIGHT_GRAY = (150,150,150)
GREENSCREEN = (0,255,0)

PUP_BODY = (254,128,163)
PUP_EYES = (47,33,55)
GILLS = (15,221,157)

FOODS = {
"batfly": ['nrg','dom'],
"blue_fruit": ['nrv','nrg'],
"bubble_fruit": ['sym','agg'],
"jellyfish": ['nrg','nrv'],
"slime_mold": ['nrg','agg'],
"eggbug_egg": ['dom','nrg'],
"firebug_egg": ['agg','sym'],
"poppycorn": ['dom','brv'],
"gooieduck": ['sym','brv'],
"lilypuck": ['agg','nrv'],
"glow_weed": ['nrv','nrg'],
"dandelion_peach": ['brv','dom'],
"neuron": ['brv','nrv'],
"adult_centi": ['brv','dom'],
"baby_centi": ['nrg','agg'],
"vulture_grub": ['dom','brv'],
"noot": ['agg','sym'],
"hazer": ['nrv','sym'],
"pomegranate": ['nrg','brv']
}

"""
savedPups = {
0: {
"id": 0,
"name": None,
"personality": {
    "agg": 0,
    "brv": 0,
    "dom": 0,
    "nrg": 0,
    "nrv": 0,
    "sym": 0
},
"color": (190,50,200)
}
}
"""


class GameKeyInput:

    def __init__(self):
        self.leftClick = self.Keyname('idle',False)
        self.refresh = self.Keyname('idle',False)

    class Keyname:

        def __init__(self,initStatus,initTrig):
            self.status = initStatus
            self.trig = initTrig


class Utils:

    def __init__(self):

        self.personality = {
            "agg": 0,
            "brv": 0,
            "dom": 0,
            "nrg": 0,
            "nrv": 0,
            "sym": 0
        }
        self.stats = {
            "bal": 0,
            "met": 0,
            "stealth": 0,
            "size": 0,
            "wideness": 0
        }
        self.physicalTraits = {
            "gills": False,
            "fluffy": False,
            "closedEyes": False,
            "noTail": False
        }
        self.color = None
        self.gillColor = None
        self.eyeColor = None
        self.dark = False
        self.currAction = 'idle'

        self.foodPrefs = [0] * 18

        self.mathf = self.MathThings()

    def rando(self):

        self.personality = {
            "agg": 0,
            "brv": 0,
            "dom": 0,
            "nrg": 0,
            "nrv": 0,
            "sym": 0
        }
        self.stats = {
            "bal": 0,
            "met": 0,
            "stealth": 0,
            "size": 0,
            "wideness": 0
        }
        self.physicalTraits = {
            "gills": False,
            "fluffy": False,
            "closedEyes": False,
            "noTail": False
        }
        self.color = None
        self.gillColor = None
        self.eyeColor = None
        self.dark = False
        self.currAction = 'idle'

        self.foodPrefs = [0] * 18

        self.setFoodPrefs()
        self.setStats()
        self.setPersonality()
        self.setPhysicalTraits()

        self.setIsDark()
        self.color = self.setColor(self.dark)
        self.gillColor = self.setGillColor()

    def setFoodPrefs(self):

        pers = self.personality

        for i in range(0,19):
            num = 0
            num2 = 0
            match i:
                case 0:
                    num = pers["nrg"]
                    num2 = pers["dom"]
                    break
                case 1:
                    num = pers["nrv"]
                    num2 = pers["nrg"]
                    break
                case 2:
                    num = pers["sym"]
                    num2 = pers["agg"]
                    break
                case 3:
                    num = pers["nrg"]
                    num2 = pers["nrv"]
                    break
                case 4:
                    num = pers["nrg"]
                    num2 = pers["agg"]
                    break
                case 5:
                    num = pers["dom"]
                    num2 = pers["nrg"]
                    break
                case 6:
                    num = pers["agg"]
                    num2 = pers["sym"]
                    break
                case 7:
                    num = pers["dom"]
                    num2 = pers["brv"]
                    break
                case 8:
                    num = pers["sym"]
                    num2 = pers["brv"]
                    break
                case 9:
                    num = pers["agg"]
                    num2 = pers["nrv"]
                    break
                case 10:
                    num = pers["nrv"]
                    num2 = pers["nrg"]
                    break
                case 11:
                    num = pers["brv"]
                    num2 = pers["dom"]
                    break
                case 12:
                    num = pers["brv"]
                    num2 = pers["nrv"]
                    break
                case 13:
                    num = pers["brv"]
                    num2 = pers["dom"]
                    break
                case 14:
                    num = pers["nrg"]
                    num2 = pers["agg"]
                    break
                case 15:
                    num = pers["dom"]
                    num2 = pers["brv"]
                    break
                case 16:
                    num = pers["agg"]
                    num2 = pers["sym"]
                    break
                case 17:
                    num = pers["nrv"]
                    num2 = pers["sym"]
                    break
                case 18:
                    num = pers["nrg"]
                    num2 = pers["brv"]
                    break

            num *= self.mathf.pushFromHalf(self.mathf.rng(),2)
            num2 *= self.mathf.pushFromHalf(self.mathf.rng(),2)
            self.foodPrefs[i] = self.mathf.clamp(
                self.mathf.lerp(
                    num - num2,
                    self.mathf.lerp(-1,1, self.mathf.pushFromHalf(self.mathf.rng(),2)),
                    self.mathf.pushFromHalf(self.mathf.rng(),2)), -1, 1
            )

    def setStats(self):
        for stat in self.stats:
            self.stats[stat] = self.mathf.rng()

    def setPhysicalTraits(self):

        if self.personality["nrg"] >= 0.65:
            if random.random() <= 0.15:
                self.physicalTraits["gills"] = True
        else:
            if random.random() <= 0.08:
                self.physicalTraits["gills"] = True


        if self.personality["sym"] >= 0.75:
            if random.random() <= 0.15:
                self.physicalTraits["fluffy"] = True
        else:
            if random.random() <= 0.08:
                self.physicalTraits["fluffy"] = True


        if self.personality["nrv"] < 0.35:
            if random.random() <= 0.12:
                self.physicalTraits["closedEyes"] = True
        else:
            if random.random() <= 0.04:
                self.physicalTraits["closedEyes"] = True

        if self.stats["bal"] < 0.35:
            if random.random() <= 0.07:
                self.physicalTraits["noTail"] = True
        else:
            if self.stats["bal"] < 0.85 and random.random() <= 0.03:
                self.physicalTraits["noTail"] = True


    def setIsDark(self):
        darkChance = 0.3 + (0.2 * self.stats["stealth"])

        if random.random() < darkChance:
            self.dark = True
            self.eyeColor = (245,245,245)
        else:
            self.dark = False
            self.eyeColor = (29,29,29)

    def setColor(self,dark):
        rng1 = self.mathf.rng()
        rng2 = self.mathf.rng()
        rng3 = self.mathf.rng()
        rng4 = self.mathf.rng()
        rng5 = self.mathf.rng()
        rng6 = self.mathf.rng()

        eye = rng1 ** (2 - 1.5 * self.stats["stealth"])

        hue = (0.15 + 0.43 * rng2 + (rng3 - 0.15 + 0.43 * rng2) * ((rng4)**1.5-self.stats["met"])) * 360
        sat = rng5 ** (0.3+0.2*self.stats["stealth"])

        if dark:
            v = 1 - (0.9 * rng6 + 0.9) ** (1.5-self.stats["stealth"])
        else:
            v = (0.75 * rng6 + 0.75) ** (1.5-self.stats["stealth"])

        lum = self.mathf.clamp01(v)

        color = self.mathf.hslTorgb(hue,sat,lum)

        return color

    def setGillColor(self):

        hue = random.random()

        sat = 0.7 + random.random() * 0.3
        lum = 0.4 + random.random() * 0.2

        color = self.mathf.hslTorgb(hue,sat,lum)

        return color

    def setPersonality(self):

        brv = 0
        nrg = 0
        sym = 0
        agg = 0
        dom = 0
        nrv = 0

        rngA1 = self.mathf.rng()
        rngA2 = self.mathf.rng()
        rngB1 = self.mathf.rng()
        rngB2 = self.mathf.rng()
        rngN1 = self.mathf.rng()
        rngN2 = self.mathf.rng()

        nums = ["brv","nrg","sym","agg","dom","nrv"]

        brv = self.mathf.pushFromHalf(1.5,self.mathf.rng())
        nrg = self.mathf.pushFromHalf(1.5,self.mathf.rng())
        sym = self.mathf.pushFromHalf(1.5,self.mathf.rng())

        agg = self.mathf.pushFromHalf(2.5,(rngA1 + (rngA2 ** 0.25) * ((nrg + brv) * (1 - sym) / 2 - rngA1)))
        dom = rngB1 + (rngB2 ** 0.25) * ((nrg + brv + agg) / 3 - rngB1)
        nrv = self.mathf.pushFromHalf(2.5,(rngN1 + (rngN2 ** 0.25) * ((nrg - brv + 1) / 2 - rngN1)))

        numsToPers = {
            "brv": brv,
            "nrg": nrg,
            "sym": sym,
            "agg": agg,
            "dom": dom,
            "nrv": nrv
        }


        for pers in nums:
            self.personality[f"{pers}"] = numsToPers.get(pers)


    class MathThings:

        def round(self,num):
            x = str(num)
            n = []
            new = []

            for i in range(0,x.count("") - 1):
                if x[i] != ".":
                    n.append(int(x[i]))
                else:
                    n.append(x[i])

            if len(n) >= 5:

                if n[4] >= 5:
                    if n[3] + 1 <= 9:
                        n[3] += 1
                    else:
                        n[3] = 0
                        if n[2] + 1 <= 9:
                            n[2] += 1
                        else:
                            n[2] = 0
                            n[0] = 1

            if len(n) >= 4:
                new = [n[0],n[1],n[2],n[3]]
            else:
                new = [n[0],n[1],n[2]]

            if new[0] == 1:
                for i in range(2,len(new)):
                    new[i] = 0

            newNum = ''.join(str(g) for g in new)

            return newNum

        def rng(self):
            n = random.randint(0,100)
            return n/100

        def pushFromHalf(self,pushExponent,val):

            if val == 0.5:
                return 0.5

            if val < 0.5:
                return self.lerpMap(val,0,0.5,0,0.5,pushExponent)

            if val > 0.5:
                return self.lerpMap(val,1,0.5,1,0.5,pushExponent)

        def lerpMap(self,val,fromA,toA,fromB,toB,exponent):

            return self.lermp(fromB, toB, math.pow(self.inverseLerp(fromA, toA, val),exponent))

        def lerp(self,a,b,t):

            return a + (b - a) * self.clamp01(t)

        def lermp(self,x,y,s):

            return x + s * (y - x)

        def inverseLerp(self,a,b,val):

            flag = True if a != b else False
            result = 0

            if flag:
                result = self.clamp01((val - a) / (b - a))

            return result

        def clamp(self,val,min,max):

            flag = True if val < min else False
            if flag:
                val = min
            else:
                flag2 = True if val > max else False
                if flag2:
                    val = max

            return val

        def clamp01(self,val):

            flag = True if val < 0 else False
            result = 0
            if flag:
                result = 0
            else:
                flag2 = True if val > 1 else False
                if flag2:
                    result = 1
                else:
                    result = val

            return result


        def hslTorgb(self,h,s,l):

            r,g,b = colorsys.hls_to_rgb(h,l,s)

            red = round(r * 255)
            green = round(g * 255)
            blue = round(b * 255)

            return(red,green,blue)


class Slugpup:

    def __init__(self):

        self.personality = None
        self.stats = None
        self.physicalTraits = None
        self.color = None
        self.eyeColor = None
        self.gillColor = None
        self.dark = None

        self.currAction = 'idle'
        self.eyeState = 'open'

        self.idleLower = False
        self.blinking = False
        self.earTwitch = False

        self.idleAnimStart = time.time()
        self.blinkStart = time.time()
        self.earStart = time.time()

        self.foodPrefs = [0] * 17

        self.escapeCount = 0
        self.rerollNoBW()

    def reroll(self):

        utils.rando()

        self.personality = utils.personality
        self.stats = utils.stats
        self.physicalTraits = utils.physicalTraits
        self.color = utils.color
        self.eyeColor = utils.eyeColor
        self.gillColor = utils.gillColor
        self.dark = utils.dark

        self.foodPrefs = [0] * 17

    def rerollNoBW(self):

        self.reroll()

        while self.color in [(0,0,0), (255,255,255)] and self.escapeCount < 50:
            self.reroll()
            self.escapeCount += 1

        if self.physicalTraits["closedEyes"]:
            self.eyeState = 'closed'
        else:
            self.eyeState = 'open'

        self.escapeCount = 0
        print(f"color: {self.color} size: {self.stats["size"]} bal: {self.stats["bal"]} met: {self.stats["met"]}")

    def draw(self):

        self.drawPup(self.currAction)

    def drawUI(self):
        wid = DISPLAY_WIDTH


    def drawPup(self,state):

        wid = DISPLAY_WIDTH - (DISPLAY_WIDTH // 6)
        hgt = wid

        xPos = (DISPLAY_WIDTH - wid) // 2
        yPos = (DISPLAY_WIDTH - hgt) // 2

        if state == 'idle':

            idle_sheet = pygame.image.load('sprites/body_idle.png').convert_alpha()
            head_sheet = pygame.image.load('sprites/ears_idle.png').convert_alpha()
            tail_sheet = pygame.image.load('sprites/tail_idle.png').convert_alpha()
            gill_sheet = pygame.image.load('sprites/gills_idle.png').convert_alpha()
            fluff_sheet = pygame.image.load('sprites/fluff_idle.png').convert_alpha()
            # make an 'extras' spritesheet pls

            pupSur = pygame.Surface((48,48)).convert_alpha()
            headSur = pygame.Surface((48,48)).convert_alpha()
            tailSur = pygame.Surface((48,48)).convert_alpha()
            gillSur = pygame.Surface((48,48)).convert_alpha()
            fluffSur = pygame.Surface((48,48)).convert_alpha()

            if time.time() - self.idleAnimStart > 0.5:
                self.idleLower = not self.idleLower
                self.idleAnimStart = time.time()

            if not self.blinking and time.time() - self.blinkStart > 1.5:
                if random.random() < 0.02:
                    self.eyeState = 'closed'
                    self.blinkStart = time.time()
                    self.blinking = True

            if self.blinking and time.time() - self.blinkStart > 0.3:
                if self.physicalTraits["closedEyes"] == False:
                    self.eyeState = 'open'
                self.blinking = False
                self.blinkStart = time.time()


            if not self.earTwitch and time.time() - self.earStart > 2.25:
                if random.random() < 0.015:
                    self.earTwitch = True
                    self.earStart = time.time()

            if self.earTwitch and time.time() - self.earStart > 0.3:
                self.earTwitch = False
                self.earStart = time.time()


            if self.earTwitch:
                headSur.blit(head_sheet, (0,0), (48,0,48,48))
            else:
                headSur.blit(head_sheet, (0,0), (0,0,48,48))
            headSur.set_colorkey(GREENSCREEN)

            if self.physicalTraits["gills"] == True:
                if self.idleLower:
                    gillSur.blit(gill_sheet, (0,0), (48,0,48,48))
                else:
                    gillSur.blit(gill_sheet, (0,0), (0,0,48,48))
                gillSur.set_colorkey(GREENSCREEN)

                with pygame.PixelArray(gillSur) as gillImg:
                    gillImg.replace(PUP_EYES,self.gillColor)

                headSur.blit(gillSur, (0,0), (0,0,48,48))

            if self.physicalTraits["fluffy"]:
                if self.earTwitch:
                    fluffSur.blit(fluff_sheet, (0,0), (48,0,48,48))
                else:
                    fluffSur.blit(fluff_sheet)
                fluffSur.set_colorkey(GREENSCREEN)
                headSur.blit(fluffSur)


            headYOffset = 0
            if self.stats["size"] <= 0.35:
                headYOffset = 1
            if self.stats["size"] <= 0.15:
                headYOffset = 2
            if self.stats["size"] >= 0.65:
                headYOffset = -1
            if self.stats["size"] >= 0.85:
                headYOffset = -2

            bodyXOffset = 0
            if self.stats["met"] >= 0.65:
                bodyXOffset = 96

            if self.idleLower:
                pupSur.blit(idle_sheet, (0,0), (48+bodyXOffset,0,48,48))
                pupSur.blit(headSur, (0,0), (0,-2-headYOffset,48,48))

            else:
                pupSur.blit(idle_sheet, (0,0), (0+bodyXOffset,0,48,48))
                pupSur.blit(headSur, (0,0), (0,0-headYOffset,48,48))

            if self.physicalTraits["noTail"] == False:
                if self.stats["bal"] < 0.5:
                    tailSur.blit(tail_sheet, (0,0), (48,0,48,48))
                else:
                    tailSur.blit(tail_sheet, (0,0), (0,0,48,48))

                tailSur.set_colorkey(GREENSCREEN)
                pupSur.blit(tailSur)

            pupSur.set_colorkey(GREENSCREEN)

            eyeImg = pygame.image.load('sprites/blink_idle.png').convert_alpha()
            eyeSur = pygame.Surface((48,48)).convert_alpha()

            if self.eyeState == 'open':
                eyeSur.blit(eyeImg, (0,0), (0,0,48,48))
            if self.eyeState == 'closed':
                eyeSur.blit(eyeImg, (0,0), (48,0,48,48))
            eyeSur.set_colorkey(GREENSCREEN)

            with pygame.PixelArray(eyeSur) as eyeImg:
                eyeImg.replace(PUP_EYES,self.eyeColor)

            if self.idleLower:
                pupSur.blit(eyeSur, (0,0), (0,-2-headYOffset,48,48))
            else:
                pupSur.blit(eyeSur, (0,0), (0,0-headYOffset,48,48))

            pupSur = pygame.transform.scale(pupSur, (wid,hgt))

            try: 
                with pygame.PixelArray(pupSur) as img:
                    img.replace(PUP_BODY,self.color)
            except:
                print("color:",self.color)

            gameDisplay.blit(pupSur, (xPos,yPos))

    def gameAction(self):

        if key.refresh.trig:
            self.rerollNoBW()
            key.refresh.trig = False




def gameloop():

    gameExit = False

    while not gameExit:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                gameExit = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    key.refresh.trig = True
                    key.refresh.status = 'pressed'

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_r:
                    key.refresh.status = 'idle'


        gameDisplay.fill(GRAY)
        pup.gameAction()
        # pup.pupAction()
        pup.draw()
        # gameClock.update()
        # gameClock.checkIfDoBlink()

        pygame.display.flip()
        clock.tick(60)

utils = Utils()
mathf = utils.MathThings()
pup = Slugpup()
key = GameKeyInput()
gameloop()
pygame.quit()
sys.exit()