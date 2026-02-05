import math
import random

N = 1000 # sample size, lifts accuracy of computation
FILENAME = "results.txt"

def main():
    g = 0
    out_file = open(FILENAME, 'w')
    for i in range(1,N+1):
        g += in_circle(rand_point())
        h = 4 * ( g / i)
        print(h,file=out_file)
    out_file.close()

def rand_point():
    x = random.uniform(-1,1)
    y = random.uniform(-1,1)
    e = [x,y]
    return e

def in_circle(e):
    f = (0,1)[math.sqrt( (e[0]**2) + (e[1]**2) ) < 1]
    return f



main()