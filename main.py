import time
from time import sleep
import random

#festive_color = "#A76D60"

def fps():
    screen.update()
    screen.ontimer(fps, 16)

fps()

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
    festive_color_dark = random.choise(theme_colors_dark)

def slow_print(text, delay):
    for letter in text:
        print(letter, flush = True, end = "\n")
        sleep(delay)

slow_print("<look at the other window!>", 0.05)
import turtle
screen = turtle.Screen()
screen.bgcolor("#E2C2C6")
screen.tracer(0)

t = turtle.Turtle()  #text-turtle
l = turtle.Turtle()  #lighting-effect-turtle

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
    t.color(festive_color, festive_color_2)

def loading_done():
    fps()
    l_presets()
    t_presets()

loading_done()