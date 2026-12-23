import time
from time import sleep
import random

player_build = "n/a"
light_digit = 0

#festive_color = "#A76D60"

def color_chooser():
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
    theme_colors_light("#CEB8B8", "#A76D60", "#F2D0A4", "#FFECCC", "#C8D6AF", "#DFEFCA", "#AFC2D5", "#92C9B1", "#FBB02D", "#9F8082")
    theme_colors_dark("#A4303F", "#870058", "#002642", "#3F6C51", "#1F1A38", "#141113", "#32453D", "#0E251B", "#2D2440", "#224870")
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

t = turtle.Turtle()  #text-turtle
l = turtle.Turtle()  #lighting-effect-turtle
f = turtle.Turtle()  #floor-turtle (player-usable)

construction_site_1 = (-20, 0)  #construction sites' y-values hopefully always same value at elast for first/first few stage(s)
current_construction_site = construction_site_1

def f_presets():
    f.hideturtle()
    f.penup()
    f.seth(0)
    f.color("#564D4A", "#5B2333") #brown, reddish-brown

def turtle_edits(player_build):
    global current_construction_site
    #global player_build
    #player_build = letter # or the other way around..?
    for letter in player_build:
        if letter in ["f" or "F"]:
            f_presets()
            f.goto(current_construction_site)
            f.right(90)
            f.forward(50)
            f.seth(0)
            f.left(180)#or right 180 degrees
            f.forward(50)
            f.left(180)  
            f.pendown()
            f.forward(100)
            f_presets()
            screen.update()
        print("[SYS]: \"" + player_build + "\" was pressed")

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
player_build = input("Try it out on this puzzle! (Press \"F\" or \"f\" to cover up the hole.)")
turtle_edits(player_build)

def fps():
    screen.update()
    screen.ontimer(fps, 16)

fps()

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
    l.color(festive_color, festive_color)
    l.stamp()

def t_presets():
    global festive_color_light
    global festive_color_dark
    global text_color
    #global festive_color_2
    t.hideturtle()
    t.penup()
    t.color(festive_color, festive_color_dark)

def loading_done():
    fps()
    l_presets()
    t_presets()

loading_done()