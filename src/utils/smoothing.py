import autopy
import math
plocX, plocY = 0, 0
smoothening = 5
wScr, hScr = autopy.screen.size()

def smooth_mouse_movement(x1, y1):
    global plocX, plocY   

    clocX = plocX + (x1 - plocX) / smoothening
    clocY = plocY + (y1 - plocY) / smoothening

    clocX = max(0, min(clocX, wScr - 1))
    clocY = max(0, min(clocY, hScr - 1))

    plocX, plocY = clocX, clocY

    return clocX, clocY

def distance(x1,y1,x2,y2):
    return math.sqrt((x2-x1)**2 + (y2-y1)**2)