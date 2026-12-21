import pygame
import sys
import math
import random
import time
import colorsys
import json
import os

pygame.init()
pygame.font.init()


DISPLAY_WIDTH = 450
DISPLAY_HEIGHT = 500

icon_img = pygame.image.load('sprites/icon.png')
SAVE_FILE = 'saved_pups.json'

gameDisplay = pygame.display.set_mode((DISPLAY_WIDTH,DISPLAY_HEIGHT))
pygame.display.set_caption('Slugpup Simulator 9000')
pygame.display.set_icon(icon_img)
clock = pygame.time.Clock()

FONT_SIZE_PERS_TEXT = 15
FONT_SIZE_SAVE_TEXT = 30
FONT_SIZE_TYPE_HEADER = 45

fontPersText = pygame.font.Font('font/ByteBounce.ttf', FONT_SIZE_PERS_TEXT)
fontSaveText = pygame.font.Font('font/ByteBounce.ttf', FONT_SIZE_SAVE_TEXT)
fontHeaderText = pygame.font.Font('font/ByteBounce.ttf', FONT_SIZE_TYPE_HEADER)

IDLE_ANIM_INTERVAL = 0.5
BLINK_INTERVAL = 1.5
BLINK_STAY_CLOSED = 0.3
EAR_TWITCH_INTERVAL = 2.25
EAR_STAY_TWITCHED = 0.3

NRG_MOD = {
'hyper': 0.4,
'high': 0.75,
'med': 1,
'low': 1.35,
'eepy': 2
}


BLACK = (0,0,0)
WHITE = (255,255,255)
DARKER_GRAY = (50,50,50)
DARK_GRAY = (80,80,80)
GRAY = (110,110,110)
LIGHT_GRAY = (150,150,150)
GREENSCREEN = (0,255,0)

PUP_BODY = (254,128,163)
PUP_EYES = (47,33,55)
GILLS = (15,221,157)

FOODS = [
"batfly",
"blue_fruit",
"bubble_fruit",
"jellyfish",
"slime_mold",
"eggbug_egg",
"firebug_egg",
"poppycorn",
"gooieduck",
"lilypuck",
"glow_weed",
"dandelion_peach",
"neuron",
"adult_centi",
"baby_centi",
"vulture_grub",
"noot",
"hazer",
"pomegranate",
"fire_egg"
]

FOOD_ROW_0 = [
"blue_fruit",
"bubble_fruit",
"slime_mold",
"poppycorn",
"gooieduck",
"lilypuck",
"glow_weed",
"dandelion_peach",
"pomegranate"
] # vegetarian stuff
FOOD_ROW_1 = [
"batfly",
"jellyfish",
"eggbug_egg",
"neuron",
"hazer",
"vulture_grub",
"firebug_egg",
"baby_centi",
"noot"
]


class GameKeyInput:

    def __init__(self):
        self.leftClick = self.Keyname('idle',False) # other status is 'pressed' unless otherwise specified
        self.refresh = self.Keyname('idle',False)
        self.save = self.Keyname('idle',False)
        self.load = self.Keyname('idle',False)
        self.toggleKeybind = self.Keyname('idle',False)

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

    def savePup(self,name):

        saveName = name
        if self.checkValidName(name):
            for i in range(0,10):
                print(str(name),str(i))
                if self.checkValidName((str(name),str(i))):
                    continue
                else:
                    saveName = str(f"{name}{i}")
                    break

        pupData = {
            "name": saveName,
            "personality": self.personality,
            "stats": self.stats,
            "physical_traits": self.physicalTraits,
            "color": self.color,
            "gill_color": self.gillColor,
            "eye_color": self.eyeColor,
            "dark": self.dark,
            "food_prefs": self.foodPrefs
        }

        if os.path.exists(SAVE_FILE):
            with open(SAVE_FILE,'r') as file:
                data = json.load(file)
            data.append(pupData)
        else:
            data = [pupData]

        with open(SAVE_FILE,'w') as file:
            json.dump(data,file,indent=4)

        print(f"saved pup {saveName}!")
        pup.inputtedText = ""

    def getSavedPups(self,all=False,name=None):

        with open(SAVE_FILE,'r',encoding='utf-8') as file:
            data = json.load(file)

        savedPups = {}

        for i in range(0,len(data)):
            savedPups[data[i]["name"]] = i

        if all:
            return savedPups

        if name != None:
            if self.checkValidName(name):
                index = savedPups.get(name)
                return data[index]

    def checkValidName(self,name):

        validNames = self.getSavedPups(all=True)

        for i in validNames.keys():
            if i == name:
                return True

        print("invalid name!")
        print(f"total names: {validNames}")
        return False

    def loadPup(self,name):

        # with open(SAVE_FILE,'r',encoding='utf-8') as file:
            # data = json.load(file)

        info = self.getSavedPups(name=name)

        # info = index

        color = tuple(info["color"])
        eye_color = tuple(info["eye_color"])
        gill_color = tuple(info["gill_color"])

        pup.personality = info["personality"] 
        pup.stats = info["stats"]
        pup.physicalTraits = info["physical_traits"]
        pup.color = color
        pup.eyeColor = eye_color
        pup.gillColor = gill_color
        pup.dark = info["dark"]

        """
        tupleVars = ["color","eye_color","gill_color"]

        for var in tupleVars:
            newVar = []
            for i in range(data[name][var]):
                newVar.append(data[name][var][i])

            data[name][var] = tuple(newVar)
"""
        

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
                    num = pers["dom"]
                    num2 = pers["brv"]
                    break
                case 7:
                    num = pers["sym"]
                    num2 = pers["brv"]
                    break
                case 8:
                    num = pers["agg"]
                    num2 = pers["nrv"]
                    break
                case 9:
                    num = pers["nrv"]
                    num2 = pers["nrg"]
                    break
                case 10:
                    num = pers["brv"]
                    num2 = pers["dom"]
                    break
                case 11:
                    num = pers["brv"]
                    num2 = pers["nrv"]
                    break
                case 12:
                    num = pers["brv"]
                    num2 = pers["dom"]
                    break
                case 13:
                    num = pers["nrg"]
                    num2 = pers["agg"]
                    break
                case 14:
                    num = pers["dom"]
                    num2 = pers["brv"]
                    break
                case 15:
                    num = pers["agg"]
                    num2 = pers["sym"]
                    break
                case 16:
                    num = pers["nrv"]
                    num2 = pers["sym"]
                    break
                case 17:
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
        # the majority of this is just recreations of the same things in Rain World's code
        # I'm learning as I go with coding, and I'm not done with a formal math education
        # so I don't really know what I'm doing too much when it comes to this stuff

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
            """
            :param val: the number getting clamped to a range
            :param min: the minimum possible value to clamp to
            :param max: the maximum possible value to clamp to
            """

            flag = True if val < min else False
            if flag:
                val = min
            else:
                flag2 = True if val > max else False
                if flag2:
                    val = max

            return val

        def clamp01(self,val):
            """
            :param val: the number getting clamped to a range of 0-1
            
            if val is greater than 1 or less than 0, it becomes 1 or 0, respectively
            if its in between, no change
            """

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
            """
            colorsys hsl_to_rgb + moving from 0-1 range to 0-255 range
            """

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
        self.nrgMod = 'med'
        # self.stateChangeTime = time.time()

        self.foodShown = False
        self.foodRect = None
        self.keybindShown = True

        self.idleLower = False
        self.blinking = False
        self.earTwitch = False

        self.idleAnimStart = time.time()
        self.blinkStart = time.time()
        self.earStart = time.time()

        self.foodPrefs = [0] * 17

        self.savedPup = False
        self.typingState = None
        self.inputtedText = ""
        self.escapeCount = 0
        self.rerollNoBW()

        self.elements = {}
        self.iconButtons = [[],[]]
        self.saveRect = None

    def reroll(self):
        """
        randomizing the slugpup
        """

        utils.rando()

        self.personality = utils.personality
        self.stats = utils.stats
        self.physicalTraits = utils.physicalTraits
        self.color = utils.color
        self.eyeColor = utils.eyeColor
        self.gillColor = utils.gillColor
        self.dark = utils.dark

        self.foodPrefs = utils.foodPrefs

    def checkBW(self,color):
        colorCheck = {
            0: 0,
            1: 0,
            2: 0
        }

        for i in range(0,3):
            if color[i] <= 15:
                colorCheck[i] = 1
            if color[i] >= 243:
                colorCheck[i] = 2

        totLows = sum(1 for c in colorCheck.values() if c == 1)
        totHighs = sum(1 for c in colorCheck.values() if c == 2)

        if totLows == 3:
            return False
        if totHighs == 3:
            return False
        if totLows == 0 and totHighs == 0:
            return True

        return True

    def rerollNoBW(self):
        """
        randomizing repeatedly until the pup isn't pure black/white
        """

        self.reroll()

        # new function to make less perceptually white/black pups
        while self.checkBW(self.color) == False and self.escapeCount < 50:
            self.reroll()
            self.escapeCount += 1

        self.savedPup = False

        if self.physicalTraits["closedEyes"]:
            self.eyeState = 'closed'
        else:
            self.eyeState = 'open'

        self.nrgMod = 'med'

        if self.personality["nrg"] >= 0.65:
            self.nrgMod = 'high'
        if self.personality["nrg"] <= 0.35:
            self.nrgMod = 'low'
        if self.personality["nrg"] <= 0.05:
            self.nrgMod = 'eepy'
        if self.personality["nrg"] >= 0.95:
            self.nrgMod = 'hyper'

        self.escapeCount = 0
        print(f"color: {self.color} size: {self.stats["size"]} bal: {self.stats["bal"]} met: {self.stats["met"]} nrg: {self.nrgMod}")

    def draw(self):

        if not self.keybindShown:

            self.drawPup(self.currAction)

            self.drawFoodDisplay()

            self.drawPersInfo()

        if self.typingState != None:
            self.drawTextInput(self.typingState)

        if self.keybindShown and self.typingState == None:
            self.drawKeybindDisplay()

    def drawFoodDisplay(self):

        if self.foodShown == False:
            foodRectHeight = 30
            self.foodRect = pygame.Rect((0,DISPLAY_HEIGHT - foodRectHeight,DISPLAY_WIDTH,foodRectHeight))
            foodSur = pygame.Surface((DISPLAY_WIDTH,foodRectHeight))
            foodSur.fill(DARK_GRAY)

            dotDotDot = pygame.image.load('sprites/epsilon.png').convert_alpha()
            dotDotDot.set_colorkey(GREENSCREEN)

            dotDotDot = pygame.transform.scale_by(dotDotDot, 6)

            epsilonX = self.foodRect.width // 2 - dotDotDot.width // 2
            epsilonY = self.foodRect.height // 2 - dotDotDot.height // 2

            foodSur.blit(dotDotDot, (epsilonX,epsilonY))

        else:
            foodRectHeight = 100
            self.foodRect = pygame.Rect((0,DISPLAY_HEIGHT-foodRectHeight,DISPLAY_WIDTH,foodRectHeight))
            foodSur = pygame.Surface((DISPLAY_WIDTH,foodRectHeight))
            foodSur.fill(DARK_GRAY)

            iconSheet = pygame.image.load('sprites/food_icons.png').convert_alpha()
            iconSize = 48

            for r in range(0,2):
                for c in range(0,9):
                    foodIconSur = pygame.Surface((24,24))
                    foodIconSur.blit(iconSheet, (0,0), (c*24,r*24,24,24))
                    foodIconSur.set_colorkey(GREENSCREEN)

                    foodIconSur = pygame.transform.scale(foodIconSur, (iconSize,iconSize))

                    iconRect = foodIconSur.get_rect()

                    foodSur.blit(foodIconSur, (0,0), ((iconSize*c + 1)/-1,(iconSize*r+1)/-1,foodSur.width,foodSur.height))

                    if r == 0:
                        if len(self.iconButtons[0]) < c + 1:
                            self.iconButtons[0].append(iconRect)
                    else:
                        if len(self.iconButtons[1]) < c + 1:
                            self.iconButtons[1].append(iconRect)

        gameDisplay.blit(foodSur, (0,DISPLAY_HEIGHT-foodRectHeight))

    def drawUI(self):

        textBoxImg = pygame.image.load('sprites/box.png')

        self.elements["persInfoSur"] = pygame.Surface((50,15)).convert_alpha()
        self.elements["persInfoSur"].blit(textBoxImg)
        self.elements["persInfoSur"].set_colorkey(GREENSCREEN)

        textPers = fontPersText.render("Personality", False, WHITE)
        self.elements["persInfoSur"] = pygame.transform.scale(self.elements["persInfoSur"], (textPers.width + 4,textPers.height + 4))

        self.elements["persInfoSur"].blit(textPers, (0,0), ((self.elements["persInfoSur"].width // 2 - textPers.width // 2) - 4,(self.elements["persInfoSur"].height // 2 - textPers.height // 2) - 4,textPers.width + 5,textPers.height + 5))
        self.elements["persInfoSur"] = pygame.transform.scale_by(self.elements["persInfoSur"],3)

        gameDisplay.blit(self.elements["persInfoSur"])

    def drawSaveButton(self):
        saveSur = pygame.Surface((75,35))
        saveSur.fill(PUP_BODY)

        if self.savedPup:
            saveText = fontSaveText.render("saved!",False,WHITE)
        else:
            saveText = fontSaveText.render("save",False,WHITE)

        saveSur.blit(saveText, (saveSur.width/2 - saveText.width/2,saveSur.height/2 - saveText.height/2))

        gameDisplay.blit(saveSur, (DISPLAY_WIDTH-saveSur.width,0))

        # self.saveRect = pygame.Rect((75,35,DISPLAY_WIDTH-75,0))
        self.saveRect = pygame.draw.rect(gameDisplay, GREENSCREEN, (75,35,DISPLAY_WIDTH-75,0))

    def drawKeybindDisplay(self):

        mainWindowSur = pygame.Surface((DISPLAY_WIDTH/1.1,DISPLAY_HEIGHT/2))
        mainWindowSur.fill(PUP_BODY)

        text = [
            "R- reroll",
            "S- save",
            "L- load",
            "K- show/hide keybinds window"
        ]

        count = 0
        indent = mainWindowSur.height // len(text) + 1

        for t in text:
            line = fontHeaderText.render(t,False,WHITE)

            mainWindowSur.blit(line, (5,count*indent))
            count += 1

        gameDisplay.blit(mainWindowSur, (DISPLAY_WIDTH/2-mainWindowSur.width/2,DISPLAY_HEIGHT/2-mainWindowSur.height/2))

    def drawTextInput(self,state="save"):

        mainWindowSur = pygame.Surface((DISPLAY_WIDTH//2,DISPLAY_HEIGHT//3))
        mainWindowSur.fill(PUP_BODY)

        inputBox = pygame.Surface((mainWindowSur.width-mainWindowSur.width//6,mainWindowSur.height//4))
        inputBox.fill(GRAY)

        label = fontHeaderText.render(state,False,WHITE)
        mainWindowSur.blit(label, (5,0))

        if self.inputtedText is not None:
            inputText = fontSaveText.render(self.inputtedText,False,WHITE)
            inputBox.blit(inputText)

        mainWindowSur.blit(inputBox, (mainWindowSur.width/2-inputBox.width/2,mainWindowSur.height/2-inputBox.height/2))

        gameDisplay.blit(mainWindowSur, (DISPLAY_WIDTH/2-mainWindowSur.width/2,DISPLAY_HEIGHT/2-mainWindowSur.height/2))

    def drawPersInfo(self):
        wid = DISPLAY_WIDTH
        height = DISPLAY_HEIGHT

        persBox = pygame.Surface((wid/2,height/2)).convert_alpha()
        persBox.fill(GREENSCREEN)
        persBox.set_colorkey(GREENSCREEN)

        textList = []

        for key in self.personality.keys():
            textList.append(fontPersText.render(f"{key}: {round(self.personality[key],2)}",False,WHITE))

        for i in range(0,6):
            if i <= 2:
                persBox.blit(textList[i], (0,0), (i * -58 -3,-1,textList[i].width * 4,textList[i].height * 4))
            else:
                persBox.blit(textList[i], (0,0), ((i - 3) * -58 -3,-13,textList[i].width * 4,textList[i].height * 4))

        persBox = pygame.transform.scale2x(persBox)

        gameDisplay.blit(persBox)

    def drawPup(self,state):
        """
        this is kinda a mess lol
        once I add more states I'll move most things outside the if block
        """

        wid = DISPLAY_WIDTH - (DISPLAY_WIDTH // 6)
        hgt = wid

        xPos = (DISPLAY_WIDTH - wid) // 2
        yPos = (DISPLAY_WIDTH - hgt) // 2

        ngMd = NRG_MOD.get(self.nrgMod)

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

            if time.time() - self.idleAnimStart > IDLE_ANIM_INTERVAL * ngMd:
                self.idleLower = not self.idleLower
                self.idleAnimStart = time.time()

            if not self.blinking and time.time() - self.blinkStart > BLINK_INTERVAL * ngMd:
                if random.random() < 0.02:
                    self.eyeState = 'closed'
                    self.blinkStart = time.time()
                    self.blinking = True

            if self.blinking and time.time() - self.blinkStart > BLINK_STAY_CLOSED * ngMd:
                if self.physicalTraits["closedEyes"] == False:
                    self.eyeState = 'open'
                self.blinking = False
                self.blinkStart = time.time()

            if not self.earTwitch and time.time() - self.earStart > EAR_TWITCH_INTERVAL * ngMd:
                if random.random() < 0.015:
                    self.earTwitch = True
                    self.earStart = time.time()

            if self.earTwitch and time.time() - self.earStart > EAR_STAY_TWITCHED * ngMd:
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

        if self.typingState == None:

            if self.keybindShown == False:
                if key.refresh.trig:
                    self.rerollNoBW()
                    key.refresh.trig = False

            if key.save.trig:
                if self.savedPup == False:
                    self.typingState = 'save'

                if self.keybindShown:
                    self.keybindShown = False

                key.save.trig = False

            if key.load.trig:
                self.typingState = 'load'

                if self.keybindShown:
                    self.keybindShown = False

                key.load.trig = False

            if key.toggleKeybind.trig:
                self.keybindShown = not self.keybindShown

                key.toggleKeybind.trig = False

            if key.leftClick.trig:
                if self.foodShown and self.foodRect != None:
                    for r in range(0,2):
                        for c in range(0,9):
                            if self.iconButtons[r][c].collidepoint(pygame.mouse.get_pos()):
                                print("icon button clicked")

                if self.foodRect != None:
                    if self.foodRect.collidepoint(pygame.mouse.get_pos()):
                        self.foodShown = not self.foodShown

                if self.saveRect != None:
                    if self.saveRect.collidepoint(pygame.mouse.get_pos()):
                        print("save sur clicked")
                        self.typingState = 'save'

                key.leftClick.trig = False


def gameloop():

    gameExit = False

    while not gameExit:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                gameExit = True

            if event.type == pygame.KEYDOWN:
                if pup.typingState != None:
                    if event.key == pygame.K_RETURN:
                        if pup.typingState == 'save':
                            utils.savePup(pup.inputtedText)
                            pup.savedPup = True
                        if pup.typingState == 'load':
                            if utils.checkValidName(pup.inputtedText):
                                utils.loadPup(pup.inputtedText)
                        pup.typingState = None
                        pup.inputtedText = ""

                    if event.key == pygame.K_ESCAPE:
                        pup.typingState = None
                        pup.inputtedText = ""

                    if event.key == pygame.K_BACKSPACE:
                        pup.inputtedText = pup.inputtedText[:-1]
                    else:
                        if len(pup.inputtedText) < 50:
                            pup.inputtedText += event.unicode

                    key.refresh.trig = False
                    key.save.trig = False
                    key.load.trig = False

                if event.key == pygame.K_r:
                    key.refresh.trig = True
                    key.refresh.status = 'pressed'
                if event.key == pygame.K_s:
                    key.save.trig = True
                    key.save.status = 'pressed'
                if event.key == pygame.K_l:
                    key.load.trig = True
                    key.load.status = 'pressed'
                if event.key == pygame.K_k:
                    key.toggleKeybind.trig = True
                    key.toggleKeybind.status = 'pressed'

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_r:
                    key.refresh.status = 'idle'
                if event.key == pygame.K_s:
                    key.save.status = 'idle'
                if event.key == pygame.K_l:
                    key.load.status = 'idle'
                if event.key == pygame.K_k:
                    key.toggleKeybind.status = 'idle'

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if key.leftClick.status == 'idle':
                        key.leftClick.trig = True
                        key.leftClick.status = 'pressed'

            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    key.leftClick.status = 'idle'

        gameDisplay.fill(GRAY)
        pup.gameAction()
        pup.draw()

        pygame.display.flip()
        clock.tick(60)

utils = Utils()
mathf = utils.MathThings()
pup = Slugpup()
key = GameKeyInput()
gameloop()
pygame.quit()
sys.exit()