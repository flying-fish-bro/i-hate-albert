import math

mag1 = None
dir1 = m * 180/math.pi
mag2 = None
dir2 =  * 180/math.pi
x1 = None
y1 = None
x2 = None
y2 = None
xfinal = None
yfinal = None

def finalxy(m1,d1,m2,d2):
    if m1 != None:
        xfinal = m1 * math.cos(d1) + m2 * math.cos(d2)
        yfinal = m1 * math.sin(d1) + m2 * math.sin(d2)
    else:
        xfinal = x1+x2
        yfinal = x2+y2
    return xfinal, yfinal

def finalmd(xfinal, yfinal):
    magfinal = math.sqrt(xfinal ** 2 + yfinal ** 2)
    dirfinal = math.atan(yfinal/xfinal) * 180/math.pi
    return magfinal, dirfinal
    
xfinal, yfinal = finalxy(mag1, dir1, mag2, dir2) if xfinal = none and yfinal=none
magfinal, dirfinal = finalmd(xfinal, yfinal)

print(magfinal)
print(dirfinal)
