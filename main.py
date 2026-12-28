import time
from time import sleep
import random

player_build = "n/a"
light_digit = 0
festive_color_dark = "#A76D60"
festive_color_light = "#CEB8B8"
theme_colors_light = ["#CEB8B8", "#A76D60", "#F2D0A4", "#FFECCC", "#C8D6AF", "#DFEFCA", "#AFC2D5", "#92C9B1", "#FBB02D", "#9F8082"]
theme_colors_dark = ["#A4303F", "#870058", "#002642", "#3F6C51", "#1F1A38", "#141113", "#32453D", "#0E251B", "#2D2440", "#224870"]
for_bottom = False

title_screen_bg = True
ready = False
instant_trace = True
done = False
spike_spawntime = False
quantity = 0
elves = 3

floor_length = 50
hole_made = False
stair_amount = 0
fixes_done = 0

f_error = False

e_pos_0 = (0, 0)
e_pos_1 = (0, 0)
e_pos_2 = (0, 0)
e_pos_3 = (0, 0)
e_pos_4 = (0, 0)
e_pos_5 = (0, 0)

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
sp_leftmost = (n_max, d_max + 100)
sp_rightmost = (p_max, d_max + 100)
sp_left_pos = (n_max, d_max)
sp_right_pos = (p_max, d_max + 100)
sp_left_neg = (n_max, d_max + 100)
sp_right_neg = (n_max, d_max)

t = turtle.Turtle()  #text-turtle
l = turtle.Turtle()  #lighting-effect-turtle
e = turtle.Turtle()  #elfs-turtle
s = turtle.Turtle()  #sides-turtle
sp = turtle.Turtle()   #spikes-turtle
bg = turtle.Turtle()  #background-turtle
p = turtle.Turtle()  #puzzle-level-up-turtle
m = turtle.Turtle()  #marker-turtle (to get dynamic coordinates; dynamic initially, constant afterwards yay)

#sys-turtles:
ff = turtle.Turtle()  #floor but by sys only

#player-turtles:
f = turtle.Turtle()  #floor-turtle (player-usable)
h = turtle.Turtle()  #hole-/tunnel-turtle (alos player-usable)

h.hideturtle()
m.hideturtle()
m.penup()
t.hideturtle
l.hideturtle()
e.hideturtle()
s.hideturtle()
ff.hideturtle()
f.hideturtle()
sp.hideturtle()
bg.hideturtle()
p.hideturtle()

construction_site_1 = (-20, 0)  #construction sites' y-values hopefully always same value at elast for first/first few stage(s)
current_construction_site = construction_site_1

def fps():
    global instant_trace
    if instant_trace == True:
        screen.update()
        screen.ontimer(fps, 16)

fps()   

def obstacle_checker():
    global hole_patched
    global puzzle_number
    global level_up
    global hole_made
    if puzzle_number == 1:
        if hole_patched == True:
            level_up = True
            next_level()
            hole_patched = False
            return
    if puzzle_number == 2:
        if hole_patched == True:
            if hole_patched == True:
                level_up = True
                next_level()
                hole_patched = False
                return
    # if e.distance(f) < 1:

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

def e_appearance():
    global e_color_1
    global e_color_2
    global size
    e_color_1 = random.choice("#478137", "#5fab49", "#5f7953", "#64bd20", "#78BC61", "#C0C781", "#4E6E58", "#84A98C", "##52796F", "#517851")
    e_color_2 = random.choice("#478137", "#5fab49", "#5f7953", "#64bd20", "#78BC61", "#C0C781", "#4E6E58", "#84A98C", "##52796F", "#517851")
    e.color(e_color_1, e_color_2)
    size = randint(1, 6)
    e.shapesize(stretch_wid = size, stretch_len = size, outline = 2)
    return

def bg_presets():
    global for_bottom
    global title_screen_bg
    bg.hideturtle()
    bg.penup()
    bg.seth(0)
    bg.left(90)
    bg.shape("square")
    bg.shapesize(stretch_wid = 20, stretch_len = 10, outline = 1)
    if for_bottom == True:
        bg.goto(0, d_max)
        if title_screen_bg == True:
            bg.color("yellow", "red")
            bg.stamp()
        else:
            bg.color("#06060a", "#06060a")  #dark indigo/navy/purplish color
        for_bottom = False
        return
    if for_bottom == False:
        bg.goto(0, u_max + 100)
        if title_screen_bg == True:
            bg.color("blue", "green")
            bg.stamp()
        else:
            bg.color("#3b3b67", "#3b3b67")  #light indigo/navy/ purplish color
        for_bottom = True
        return

def bg_bottom():
    global spike_spawntime
    global for_bottom
    for_bottome = True
    if spike_spawntime == True:
        bg_presets()
        bg.stamp()
        bg_presets()
        bg.stamp()

def sp_presets():  #spikes
    global spike_spawntime
    global spike_height
    spike_spawntime = True
    bg_presets()
    sp.hideturtle()
    sp.penup()
    sp.color("gray", "gray")
    sp.shape("triangle")
    sp.shapesize(stretch_wid = 2, stretch_len = 4, outline = 1)
    sp.goto(sp_leftmost)
    sp.seth(0)
    sp.left(90)
    sp.backward(50)
    sp.seth(0)
    sp.left(90)
    sp.backward(50)
    bg_bottom()
    if spike_spawntime == True:
        if stair_amount > 0:
            spike_height = 0
            for growing_spikes in range(20):
                sp.stamp()
                #sp.right(90)
                sp.seth(0)
                sp.forward(30)
                sp.left(90)
                sp.forward(spike_height)
                sp.shapesize(stretch_wid = 2, stretch_len = 2 + spike_height, outline = 1)
                spike_height += 2
                if spike_height >= 10:
                    spike_height = 8
                screen.update()
        for spikes in range(20):
            sp.stamp()
            #sp.right(90)
            sp.seth(0)
            sp.forward(30)
            sp.left(90)
            screen.update()
        spike_spawntime = False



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
        e.penup()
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
    global quantity
    global elves
    global e_pos_0
    global e_pos_1
    global e_pos_2
    global e_pos_3
    global e_pos_4
    global e_pos_5
    e_presets()
    # if puzzle_number == 1:
        #hole_patched = False #test
    if hole_patched == True and solved == True:
        ready = True
        e.showturtle()
        e.penup()
        e_falling()
        e.pendown()
        f_setup()
        e.speed(1)
        if puzzle_number == 4:
            e.penup()
            e.goto(elf_leftmost)
            e.pendown()
            e.goto(-100, 35)
            e.seth(0)
            e.forward(75)
            e.goto(0, -15)
            e.seth(0)
            e.forward(75)
            e.goto(elf_rightmost)
        if puzzle_number == 5:
            e.penup()
            e.goto(elf_leftmost)
            e.pendown()
            e.goto(-25, 25)
            e.seth(0)
            e.forward(100)
            e.seth(0)
            e.goto(elf_rightmost)
        if puzzle_number in [1, 2]:
            e.goto(elf_rightmost)
        if puzzle_number == 3:
            e.goto(e_pos_0)
            e.left(90)
            e.forward(6)
            e.seth(0)
            e.goto(e_pos_1)
            e.left(90)
            e.forward(6)
            e.goto(e_pos_2)
            e.seth(0)
            e.left(90)
            e.forward(6)
            e.goto(e_pos_3)
            e.seth(0)
            e.left(90)
            e.forward(6)
            e.goto(e_pos_4)
            e.seth(0)
            e.left(90)
            e.forward(6)
            e.goto(e_pos_5)
            e.goto(elf_rightmost)
        obstacle_checker()
        quantity -= 1
        if quantity > 1:
            quantity = elves
            for elves_sent in range(elves):
                e_appearance()
                e_falling()
                e.speed(1)
                e.goto(elf_rightmost)
                elves -= 1
                if elves == 0:
                    quantity = 0
                    return
    else:
        if e.distance(f) <= 1:
            fall = True
            oof_fell()
    return
    # if puzzle_number == 2:
    #     if hole_patched == True and solved == True:
    #         ready = True
    #         obstacle_checker()

       
def f_presets():
    global done
    #f.clear()
    # if round_over == True:
    #     return
    f.shapesize(stretch_wid = 3, stretch_len = 3, outline = 1)
    #if done == False:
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

def h_presets():
    h.hideturtle()
    h.penup()
    h.shape("square")
    h.color("brown", "brown")
    h.pensize(8)

def f_setup():  #for prepping for elf-release!
    global floor_length
    f.seth(0)
    f.left(90)
    f.forward(10)
    f.shape("square")
    f.shapesize(stretch_wid = floor_length, stretch_len = floor_length, outline = 1)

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
    s.shapesize(stretch_wid = 5, stretch_len = 20, outline = 2)
    s.color("black", "black")
    #s.color("#cafcfb", "#EEFBF3") #two icy-blues for the side-terrain!
    s.pensize(3)
    s.seth(0)
    s.left(90)

def l_presets():
    global festive_color_light
    global festive_color_dark
    #global festive_color_2
    global text_color
    global theme_color
    #global text_color_2
    global title_screen_bg
    l.shape("circle")
    len_variations = random.randint(3, 5)
    width_variations = random.randint(1, 2)
    l.shapesize(stretch_wid = int(width_variations), stretch_len = int(len_variations), outline = 2)
    if title_screen_bg == True:
        for lights in range(8):
            rotation_pool = random.randint(1, 175)
            x_coordinate_pool = random.randint(-200, 200)
            y_coordinate_pool = random.randint(-200, 200)
            l.hideturtle()
            l.penup()
            l.goto(x_coordinate_pool, y_coordinate_pool)
            color_chooser()
            l.left(rotation_pool)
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

def p_clear():
    p.clear()

def p_presets():
    global level_text
    global puzzle_number
    lvl_text_choices = ["Puzzle " + str(puzzle_number) + "!", "Next puzzle!", "Santa\'s watching...", "nice!"]
    level_text = random.choice(lvl_text_choices)
    p.hideturtle()
    p.penup()
    p.color("white", "white")
    p.goto(0, 100)

def make_way():
    global level_up
    if level_up == True:
        level_up = False
        e.clear()
        e_presets()
        e.hideturtle()
        ff.clear()
        f.clear()

def next_level():
    global level_up
    global puzzle_number
    if level_up == True:
        puzzle_number += 1
        p_presets()
        p.write(level_text, align = "center", font = ("Courier New", 15, "italic"))
        screen.ontimer(p_clear, 3000)
        if puzzle_number in [2, 3]:
            screen.ontimer(make_way, 2500)
            puzzle_2()
        # if puzzle_number == 3:
        #     puzzle_3()
        return

def loading_done():
    fps()
    l_presets()
    t_presets()

def sides():  #mountains
    s_presets()
    #s.goto(leftest)
    s.goto(-150, 0)
    s.seth(0)
    s.left(90)
    s.backward(80)
    s.seth(0)
    s.left(90)
    s.stamp()
    #s.goto(rightest)
    s.goto(150, 0)
    s.seth(0)
    s.left(90)
    s.backward(80)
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
    #sp.showturtle()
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
    ff.hideturtle()
    ff.goto(leftmost)
    ff.pendown()
    ff.speed(5)
    ff.seth(0)
    ff.goto(-50, 0)
    ff.penup()
    ff.forward(50)
    ff.pendown()
    ff.goto(rightmost)
    ff.penup()
    #elf_spawner()

def puzzle_2():
    global puzzle_number
    global instant_trace
    #next_level()
    puzzle_number = 2
    sides()
    sp_presets()
    #sp.showturtle()
    screen.update()
    instant_trace = True  #or False?
    screen.tracer(0)
    fps()
    f_presets()
    ff_presets()
    ff.speed(5)
    ff.goto(leftmost)
    ff.seth(0)
    ff.pendown()
    ff.goto(-50, 0)
    ff.penup()
    ff.goto(0, 0)
    ff.pendown()
    ff.goto(rightmost)
    ff.penup()
    return

def ff_stairs():
    global stair_amount
    global current_construction_site
    # global e_point
    ff.pendown()
    for stairs in range(stair_amount):
        ff.seth(0)
        ff.forward(25)
        # m.goto(ff.pos())
        ff.left(90)
        ff.forward(5)
    # f.hideturtle()
    # f.penup()
    # f.goto(ff.pos())
    stair_amount = 0
    current_construction_site = ff.pos()
    return

def puzzle_3():
    global puzzle_number
    global instant_trace
    global stair_amount
    global spike_spawntime
    global e_pos_0
    global e_pos_1
    global e_pos_2
    global e_pos_3
    global e_pos_4
    global e_pos_5
    if puzzle_number != 3:
        next_level()
    puzzle_number = 3
    stair_amount = 5
    sides()
    spike_spawntime = True
    sp_presets()
    screen.update()
    instant_trace = True
    screen.tracer(0)
    fps()
    ff_presets()
    f_presets()
    ff.speed(5)
    ff.goto(leftmost)
    ff.pendown()
    m.goto(ff.pos())
    m.seth(0)
    m.forward(20)
    e_pos_0 = m.pos()
    m.left(90)
    m.forward(10)
    m.seth(0)
    m.forward(20)
    e_pos_1 = m.pos()
    m.left(90)
    m.forward(10)
    m.seth(0)
    m.forward(20)
    e_pos_2 = m.pos()
    m.left(90)
    m.forward(10)
    m.seth(0)
    m.forward(20)
    e_pos_3 = m.pos()
    m.left(90)
    m.forward(10)
    m.seth(0)
    m.forward(20)
    e_pos_4 = m.pos()
    m.left(90)
    m.forward(10)
    m.seth(0)
    m.forward(20)
    e_pos_5 = m.pos()
    ff_stairs()  #5 stairs
    ff.seth(0)
    ff.pendown()
    f.hideturtle()
    # f.penup()
    # f.goto(ff.pos())
    ff.forward(25)
    ff.penup()
    ff.forward(25)  #floor-gap
    ff.pendown()
    ff.goto(rightmost)
    ff.penup()
    screen.update()

def puzzle_4():
    global puzzle_number
    global spike_spawntime
    if puzzle_number != 4:
        next_level()
    puzzle_number = 4
    spike_spawntime = True
    sp_presets()
    sides()
    screen.update()
    ff_presets()
    ff.speed(5)
    f_presets()
    ff.penup()
    ff.goto(leftmost)
    ff.pendown()
    ff.goto(-100, 35)
    ff.seth(0)
    ff.forward(25)
    ff.penup()
    ff.forward(25)
    ff.pendown()
    ff.forward(25)
    ff.goto(0, -15)
    ff.seth(0)
    ff.forward(25)
    ff.penup()
    ff.forward(25)
    ff.pendown()
    ff.forward(25)
    ff.goto(rightmost)
    screen.update()

def puzzle_5():
    global puzzle_number
    global spike_spawntime
    if puzzle_number != 5:
        next_level()
    puzzle_number = 5
    sides()
    spike_spawntime = True
    sp_presets()
    screen.update()
    ff_presets()
    f_presets()
    ff.clear()
    f.clear()
    ff.penup()
    ff.goto(leftmost)
    ff.pendown()
    ff.seth(0)
    ff.forward(50)
    ff.goto(-25, 25)
    ff.seth(0)
    ff.forward(50)
    ff.color("red", "red")
    ff.pensize(10)
    ff.left(90)
    ff.forward(50)  #needs Hole ("h")
    ff.seth(0)
    ff.forward(50)
    ff.right(90)
    ff.forward(50)
    ff.pensize(5)
    ff.color("#EEFBF3", "#EEFBF3")
    ff.goto(rightmost)
    screen.update()

def turtle_edits(player_build):
    global current_construction_site
    global elf_time
    global secs
    global hole_patched
    global solved
    global done
    global floor_length
    global puzzle_number
    global fixes_done
    global f_error
    #global player_build
    #player_build = letter # or the other way around..?
    for letter in player_build:
        if letter in ["n", "N"]:
            elf_time = "y"
            return
        if letter in ["h", "H"]:
            if puzzle_number == 5:
                current_construction_site = (25, 25)
                floor_length = 50  #just reusing this varaible for the hole feature, too
                h_presets()
                h.penup()
                h.goto(current_construction_site)
                h.pendown()
                h.seth(0)
                h.forward(50)
        if letter in ["f", "F"]:
            # fixes_done = 0  #0/2
            if puzzle_number == 4:
                fixes_done = 0
                if fixes_done == 0:
                    current_construction_site = (-75, 35)
                    floor_length = 25
                    f_presets()
                    f.penup()
                    f.goto(current_construction_site)
                    f.seth(0)
                    f.pendown()
                    f.forward(floor_length)
                    f.penup()
                    f_presets()
                    screen.update()
                    fixes_done += 1
                    elf_time = input("Ready? (y/n)  ")
                    return
                if fixes_done == 1:
                    current_construction_site = (25, -15)
                    floor_length = 25
                    f_presets()
                    f.penup()
                    f.goto(current_construction_site)
                    f.pendown()
                    f.seth(0)
                    f.forward(floor_length)
                    f.penup()
                    f_presets()
                    screen.update()
                    fixes_done += 1
                    elf_time = input("Ready? (y/n)  ")
                    hole_patched = True
                    solved = True
                    elf_spawner()
                    print(" ")
                    slow_print("Sending an elf!", secs)
                    return
            if puzzle_number == 3:
                current_construction_site = f.pos()
                floor_length = 25
                f_presets()
                f.pendown()
                f.goto(current_construction_site)
                f.seth(0)
                f.forward(floor_length)
                f.penup()
                f_presets()
                done = True
                screen.update()
            if puzzle_number in [1, 2]:
                f_presets()
                f.goto(current_construction_site)
                # f.right(90)
                # f.forward(0)
                f.seth(0)
                f.left(180)#or right 180 degrees
                f.forward(25)
                f.left(180)  
                f.pendown()
                f.forward(floor_length + 15)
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
                return
            if elf_time == "n":
                if puzzle_number == 1:
                    separated_print("FIIIINE.", secs)
                    print(" ")
                    slow_print("Starting in 5...", secs)
                    print(" ")
                    slow_print("4, 3, 2, 1, 0", 0.3)
                    print(" ")
                    elf_spawner()
                    return
                else:
                    return
        else:
            print("[SYS]: Please try pressing \"f\" or \"F\"")
            f_error = True
            return
            #turtle_edits(player_build)

l_presets()
bg_presets()
title_screen_bg = False
l.goto(0, 0)
l.color("#6d2228", "#84a959") #red and green (shades)
l.seth(0)
l.left(90)
l.shapesize(stretch_wid = 12, stretch_len = 3, outline = 2)
l.stamp()
l.color("black", "black")
l.write("Mission Save Xmas", align = "center", font = ("Impact", 15, "bold"))

slow_print("Welcome, Elf! Santa needs you. Gather your tools and let\'s go!!", 0.005)
print(" ")
slow_print("Now, are you a Novice or Expert Elf? (this will determine the speed of the text)", 0.005)
print(" ")
speed_mode = input("(\"e\" for expert; \"n\" for novice):  ")
if speed_mode in ["expert", "Expert", "e", "E"]:
    secs = 0.005
if speed_mode in ["n", "N", "Novice", "novice"]:
    secs = 0.05
for gap in range(3):
    print(" ")
slow_print("Perfect! Please take a hot second to resize both this and the other window as needed. You\'ll want to have both at-hand for your convenience as you save Christmas!", secs)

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
l.clear()
bg.clear()
puzzle_1()
f.hideturtle()  #???
#f_setup()
#f_presets()
player_build = input("Try it out on this puzzle! (Press \"F\" or \"f\" to cover up the hole.)")
turtle_edits(player_build)
elf_time = "n/a"
puzzle_2()
for gap in range(5):
    print(" ")
slow_print("Nice job, but that was an easy one. Here\'s the real format: (rmb: you can only type one letter at a time!!)", secs)
print(" ")
player_build = input("First fix?  ")
turtle_edits(player_build)
print(" ")
player_build = input("2nd fix?  (type \"n\" or \"N\" if none)  ")
turtle_edits(player_build)
print(" ")
if elf_time == "n":
    print(" ")
    slow_print(">> Look closely at the puzzle! Are you sure you aren't already done?", secs)
    print(" ")
    elf_time = input("Type \"y\" or \"n\":  ")
    turtle_edits(player_build)
for gap in range(5):
    print(" ")

slow_print("You did it!", secs)
ff.clear()
print(" ")
elf_time = "n/a"

puzzle_3()
for gap in range(5):
    print(" ")
slow_print("Here's something new for you to try out: ", secs)
print(" ")
player_build = input("1st fix:  ")
turtle_edits(player_build)
print(" ")
player_build = input("2nd fix?  (again, type \"n\" or \"N\" if the pathway is already elf-ready)  ")
turtle_edits(player_build)

elf_time = "n/a"
for gap in range(5):
    print(" ")
slow_print("... you might need a promotion..", secs)
print(" ")
lined_print("BUT.. ", secs)
print(" ")
separated_print("There's more >:)", secs)
print(" ")
ff.clear()
sp.clear()
f.clear()
e.clear()
ff_presets()
sp_presets()
f_presets()
e_presets()
puzzle_4()
player_build = input("1st Fix:  ")
turtle_edits(player_build)
print(" ")
player_build = input("2nd Fix?  (type \"n\" or \"N\" if none is needed)  ")
turtle_edits(player_build)
if elf_time == "y" and fixes_done == 2:
    hole_patched = True
    solved = True
    elf_spawner()
    elf_time = "n/a"

slow_print("Not working?", secs)
skip = input("Type \"skip\" to skip this level!  ")
if skip == "skip":
    elf_time = "n/a"
    puzzle_5()

print(" ")
slow_print("Now something (in red) is obstructing elves' paths! They can\'t climb up this one...", secs)
print(" ")
slow_print("Are ya gonna help the elves do their jobs, or what..", secs)
print(" ")
separated_print("Toolbox:", secs)
print(" ")
lined_print("WHF", secs)
print(" ")
slow_print("Wall, Hole, and Floor. Which should you use to fix this pathways for the elves??", secs)
player_build = input("First fix:  ")
if player_build not in ["h", "H"]:
    print(" ")
    slow_print("Try again!!", secs)
    player_build = input("First fix (but it\'s your 2nd attempt..)  ")
    if player_build in ["h", "H"]:
        turtle_edits(player_build)
if player_build in ["H", "h"]:
    turtle_edits(player_build)
if f_error == True:
    print(" ")
    slow_print("Sys. glitch! Don\'t worry, just retry your previous action.", secs)
    print(" ")
    f_error = False
    turtle_edits(player_build)
    slow_print("Error, still?", secs)
    print(" ")
    skip = input("Would you like to skip this stage?  (y/n)  ")
    if skip == "y":
        elf_time = "y"
        elf_spawner()
    if skip == "n":
        print(" ")
        slow_print("retrying...", secs)
        print(" ")
        turtle_edits(player_build)
print(" ")
elf_time = input("Ready for the elf?  (y/n)  ")
if elf_time == "y":
    elf_spawner()
if elf_time == "n":
    print(" ")
    slow_print("You sure?", secs)
    print(" ")
    elf_time = input("Are you ready ... now??  (y/n)  ")
    if elf_time == "y":
        elf_spawner()
    if elf_time == "n":
        print(" ")
        slow_print("Naw, ima call in that elf, now :P", secs)
        elf_time = "y"
        elf_spawner()

#loading_done()

screen.mainloop()