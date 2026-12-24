import time
from time import sleep
import random

player_build = "n/a"
light_digit = 0
festive_color_dark = "#A76D60"
festive_color_light = "#CEB8B8"
theme_colors_light = ["#CEB8B8", "#A76D60", "#F2D0A4", "#FFECCC", "#C8D6AF", "#DFEFCA", "#AFC2D5", "#92C9B1", "#FBB02D", "#9F8082"]
theme_colors_dark = ["#A4303F", "#870058", "#002642", "#3F6C51", "#1F1A38", "#141113", "#32453D", "#0E251B", "#2D2440", "#224870"]

ready = False
instant_trace = True
done = False
spike_spawntime = False

#festive_color = "#A76D60"

def color_chooser():
    global theme_colors_light
    global theme_colors_dark
    global festive_color_light
    #global festive_color_2
    global text_color
    #global text_color_2
    global theme_color
    global light
    global light_digit
    global festive_color_dark
    light_digit += random.randint(1, 5)
    if light_digit >= 3:
        light = True
        text_color = festive_color_light
        theme_color = festive_color_dark
    else:
        light_digit = False
        text_color = festive_color_dark
        theme_color = festive_color_light
    theme_colors_light = ["#CEB8B8", "#A76D60", "#F2D0A4", "#FFECCC", "#C8D6AF", "#DFEFCA", "#AFC2D5", "#92C9B1", "#FBB02D", "#9F8082"]
    theme_colors_dark = ["#A4303F", "#870058", "#002642", "#3F6C51", "#1F1A38", "#141113", "#32453D", "#0E251B", "#2D2440", "#224870"]
    festive_color_light = random.choice(theme_colors_light)
    festive_color_dark = random.choice(theme_colors_dark)

def lined_print(text, delay):
    for letter in text:
        print(letter, flush = True, end = "\n")
        sleep(delay)
    
def separated_print(text, delay):
    for letter in text:
        print(letter, flush = True, end = " ")
        sleep(delay)

def slow_print(text, delay):
    for letter in text:
        print(letter, flush = True, end = "")
        sleep(delay)

import turtle
screen = turtle.Screen()
screen.bgcolor("#E2C2C6")
screen.tracer(0)

width = screen.window_width()
height = screen.window_height()
u_max = height / 2
d_max = u_max * -1
p_max = width / 2
n_max = p_max * -1
leftmost = (n_max, 0)
leftest = (n_max - 200, 0)
rightmost = (p_max, 0)
rightest = (p_max - 200, 0)
elf_rightmost = (p_max, 10)
elf_leftmost = (n_max, 10)
sp_leftmost = (n_max, d_max + 50)
sp_rightmost = (p_max, d_max - 50)

t = turtle.Turtle()  #text-turtle
l = turtle.Turtle()  #lighting-effect-turtle
e = turtle.Turtle()  #elfs-turtle
s = turtle.Turtle()  #sides-turtle
sp = turtle.Turtel()   #spikes-turtle

#sys-turtles:
ff = turtle.Turtle()  #floor but by sys only

#player-turtles:
f = turtle.Turtle()  #floor-turtle (player-usable)

t.hideturtle
l.hideturtle()
e.hideturtle()
s.hideturtle()
ff.hideturtle()
f.hideturtle()
sp.hideturtle()

construction_site_1 = (-20, 0)  #construction sites' y-values hopefully always same value at elast for first/first few stage(s)
current_construction_site = construction_site_1

def fps():
    global instant_trace
    if instant_trace == True:
        screen.update()
        screen.ontimer(fps, 16)

fps()

def e_presets():
    e.hideturtle()
    e.penup()
    e.color("#ccfccb", "#ccfccb")  #minty-tea green (bright and light green!)
    e.goto(leftmost)
    e.seth(0)
    e.left(90)
    e.forward(100)
    e.seth(0)
    e.right(90)

def sp_presets():
    global spike_spawntime
    sp.hideturtle()
    sp.penup()
    sp.color("gray", "gray")
    sp.shape("triangle")
    sp.shapesize(stretch_wid = 3, stretch_len = 4, outline = 1)
    sp.goto(sp_leftmost)
    sp.seth(0)
    sp.left(90)
    if spike_spawntime == True:
        for spikes in range(20):
            sp.stamp()
            sp.right(90)
            sp.seth(0)
            sp.left(90)
            spike_spawntime = False
            screen.update()


#e_presets()

def oof_fell():
    global fall
    e_presets()
    if fall == True:
        e.goto(f.pos())
        e.seth(0)
        e.right(90)
        e.goto(e.xcor(), d_max)
        print(" ")
        print("[SYS]:  Oh no, you let a fellow elf fall!")

def e_falling():
    global ready
    global instant_trace
    if ready == True:
        instant_trace = False
        fps()
        screen.tracer(1)
        e.showturtle()
        e.pendown()
        e.speed(1)
        e.forward(15)
        e.speed(0.8)
        e.forward(75)  #funny fall anim, hopefully successful!!
        e.seth(0)

# def e_falling():
#     global ready
#     global instant_trace
#     global fall
#     if ready == True:
#         instant_trace = False
#         fps()
#         screen.tracer(1)
#         e.showturtle()
#         e.pendown()
#         e.speed(1)
#         if fall == False:
#             e.forward(15)
#             e.speed(0.8)
#             e.forward(75)  #funny fall anim, hopefully successful!!
#             e.seth(0)
#         if fall == True:
#             e.forward
            


def elf_spawner():
    global puzzle_number
    global ready
    global instant_trace
    global leftmost
    global rightmost
    global fall
    e_presets()
    if puzzle_number == 1:
        hole_patched = False #test
        if hole_patched == True and solved == True:
            ready = True
            e_falling()
            e.speed(1.5)
            e.goto(elf_rightmost)
        else:
            if e.distance(f) <= 1:
                fall = True
                oof_fell()
       
def f_presets():
    global done
    if done == False:
        f.hideturtle()
        f.penup()
        f.seth(0)
        f.pensize(8)
        f.color("#564D4A", "#5B2333") #brown, reddish-brown
    if done == True:
        f.penup()
        f.seth(0)
        f.left(90)
        f.forward(10)
        done = False

def ff_presets():
    ff.hideturtle()
    ff.penup()
    ff.seth(0)
    ff.pensize(5)
    ff.color("#EEFBF3", "#EEFBF3")  #snow/icy-blue

def s_presets():
    s.hideturtle()
    s.penup()
    s.shape("triangle")
    s.shapesize(stretch_wid = 5, stretch_len = 7, outline = 2)
    s.color("#cafcfb", "#EEFBF3") #two icy-blues for the side-terrain!
    s.pensize(3)
    s.seth(0)
    s.left(90)

def sides():
    s_presets()
    s.goto(leftest)
    s.seth(0)
    s.left(90)
    s.forward(40)
    s.stamp()
    s.goto(rightest)
    s.seth(0)
    s.left(90)
    s.forward(40)
    s.stamp()
    screen.update()

def puzzle_1():
    global leftmost
    global rightmost
    global puzzle_number
    global ready
    global instant_trace
    #global instant_trace
    screen.bgcolor("#22223B")  #dark-navy sky blue
    sides()
    sp_presets()
    screen.update()
    puzzle_number = 1
    #screen.clear()
    instant_trace = False
    fps()
    screen.tracer(1)
    f_presets()
    ff_presets()
    ff.speed(5)
    # ff.showturtle()
    # screen.bgcolor("yellow")
    # ff.goto(leftmost)
    # ff.pendown()
    # ff.goto(-20, 0)
    # ff.penup()
    # ff.seth(0)
    # ff.forward(100)
    # ff.pendown()
    # ff.goto(rightmost)
    #elf_spawner()
    ff.goto(leftmost)
    ff.pendown()
    ff.speed(5)
    ff.seth(0)
    ff.goto(-20, 0)
    ff.penup()
    ff.forward(25)
    ff.pendown()
    ff.goto(rightmost)
    #elf_spawner()

def turtle_edits(player_build):
    global current_construction_site
    global elf_time
    global secs
    global hole_patched
    global solved
    global done
    #global player_build
    #player_build = letter # or the other way around..?
    for letter in player_build:
        if letter in ["f", "F"]:
            f_presets()
            f.goto(current_construction_site)
            f.right(90)
            f.forward(0)
            f.seth(0)
            f.left(180)#or right 180 degrees
            f.forward(25)
            f.left(180)  
            f.pendown()
            f.forward(50)
            done = True
            f_presets()
            screen.update()
            print("[SYS]: \"" + player_build + "\" was pressed")
            elf_time = input("Ready? (y/n)  ")
            if elf_time == "y":
                slow_print("Here comes the elf!", secs)
                hole_patched = True
                solved = True
                elf_spawner()
            if elf_time == "n":
                separated_print("FIIIINE.", secs)
                print(" ")
                slow_print("Starting in 5...", secs)
                print(" ")
                slow_print("4, 3, 2, 1, 0", 0.3)
                print(" ")
                elf_spawner()
        else:
            print("[SYS]: Please try pressing \"f\" or \"F\"")
            turtle_edits(player_build)

slow_print("Welcome, Elf! Santa needs you. Gather your tools and let\'s go!!", 0.05)
print(" ")
slow_print("Now, are you a Novice or Expert Elf? (this will determine the speed of the text)", 0.05)
print(" ")
speed_mode = input("(\"e\" for expert; \"n\" for novice):  ")
if speed_mode in ["expert", "Expert", "e", "E"]:
    secs = 0.005
if speed_mode in ["n", "N", "Novice", "novice"]:
    secs = 0.05
for gap in range(3):
    print(" ")
slow_print("Perfect! Please take a hot second to resize both this and the other window as needed. You\'ll want to have both at-hand for your convenience as you save Christmas!", secs)

def load_msg_randomizer():
    global secs
    global load_msgs
    load_messages = ["LOADING... :>", "We know that it\'s cold up there, but give us a hot second to load, tyy!", "Time is of the essence! Dw, we're getting there :D"]
    load_msgs = random.choice(load_messages)
    print(" ")
    print(" ")
    separated_print(load_msgs, secs)
    print(" ")
    print(" ")

load_msg_randomizer()

print(" ")
slow_print("<look at the other window!>", 0.05)
print(" ")

for gap in range(5):
    print(" ")
slow_print("Your Toolbox:", secs)
print(" ")
slow_print("\"W\"-- Wall\n\"F\" -- Floor\n\"H\" -- Hole", secs)
print(" ")
input("<Press Enter to continue>")
puzzle_1()
player_build = input("Try it out on this puzzle! (Press \"F\" or \"f\" to cover up the hole.)")
turtle_edits(player_build)

def l_presets():
    global festive_color_light
    global festive_color_dark
    #global festive_color_2
    global text_color
    global theme_color
    #global text_color_2
    
    l.hideturtle()
    l.penup()
    l.goto(-20, 50)
    color_chooser()
    l.color(festive_color_dark, festive_color_light)
    l.stamp()

def t_presets():
    global festive_color_light
    global festive_color_dark
    global text_color
    #global festive_color_2
    t.hideturtle()
    t.penup()
    t.color(festive_color_dark, festive_color_dark)

def loading_done():
    fps()
    l_presets()
    t_presets()

loading_done()

screen.mainloop()