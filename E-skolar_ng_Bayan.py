#IMPORTS:
import sys
    # was imported so that we can use sys.exit() when we needed.
from datetime import datetime
    # was imported so that the oblation image will change based on the time on your computer.
import random
    # was imported so that we can do probability/random rolling in some parts of the code.
import winsound
    # was imported so that we can use it to play background music and maybe some sfx.
from playsound import playsound
    # was imported so that we can play sfx and won't interrupt the winsound module from playing.
from tkinter import *
    # was imported to do all of this
from PIL import Image, ImageTk
    # was imported so that we can resize image


#EFFECT FUNCTIONS:
def slowprint(window ,widget, text, delay, index=1, start_index=0):
    # This function is used to slowly print/simulate typing in some parts of the code.
    widget.config(text=text[start_index: index])
    widget.config(text=text[start_index: index] + "|")
    index += 1
    if index-1 == len(text):
        widget.config(text=text[start_index: index])
    return window.after(delay, slowprint, window, widget, text, delay, index) if index <= len(text) else None


def slowtext(window ,widget, text, delay, index=1, start_index=0):
    # This function is used to slowly print/simulate typing the dialogues of the events.
    event_dialogue.delete("1.0","end")
    index += 1
    text_type = text[start_index: index] + '|'
    event_dialogue.insert(END, text_type)
    if index-1 == len(text):
        event_dialogue.delete("1.0","end")
        event_dialogue.insert(END, text[start_index: index])
    return window.after(delay, slowtext, window, widget, text, delay, index) if index <= len(text) else None


def menu_photo():
    # This function checks the time using the datetime module and adjusts the oblation photo based on it.
    time_now = datetime.now().strftime("%H")
    if 5 <= int(time_now) < 12:
        return 'iskolar_day'
    elif  12 <= int(time_now) <=18:
        return 'iskolar_noon'
    else:
        return 'iskolar_night'


def while_hovering(e):
    # This function uses the event <Enter> and is used when you hover over buttons so that they will increase in size.
    if e.widget == next_event_button:
        e.widget.config(font=("Small fonts", 20, 'bold'))
    else:
        e.widget.config(font=("Small fonts", 25, 'bold'), width=18)

def stop_hovering(e):
    # This function uses the event <Leave> and it returns the buttons to it original size after no longer hovering.
    if e.widget == next_event_button:
        e.widget.config(font=("Small fonts", 20))
    else:
        e.widget.config(font=("Small fonts", 25), width=18)


def e_while_hovering(e):
    # This function uses the event <Enter> and is used when you hover over events so that they will increase in size
    event_photo.config(image=hover_event_image)
    event_photo.place_configure(y=88)
    event_photo.lift()

def e_stop_hovering(e):
    # This function uses the event <Leave> and it returns the events to it original size after no longer hovering.
    event_photo.config(image=event_image)
    event_photo.place_configure(y=100)
    minititle_frame.lift()
    black_frame.lift()
    name_frame.lift()
    copyright_frame.lift()
    frame_of_a_failure.lift()
    copyright_frame.lift()


def s_while_hovering(e):
    # This function is used when you hover over your stats and it displays information about them.
    if e.widget == health:
        health_informational_frame.place(relx=0.734375, y=580, anchor=N, width=390, height=66)
    elif e.widget == mood:
        mood_informational_frame.place(relx=0.734375, y=580, anchor=N, width=390, height=66)
    elif e.widget == money:
        money_informational_frame.place(relx=0.734375, y=580, anchor=N, width=390, height=66)
    elif e.widget == study:
        study_informational_frame.place(relx=0.734375, y=580, anchor=N, width=390, height=66)
    elif e.widget == social:
        social_informational_frame.place(relx=0.734375, y=580, anchor=N, width=390, height=66)

def s_stop_hovering(e):
    # This function is used when you no longer hover over your stats and it removes the information.
    if e.widget == health:
        health_informational_frame.place_forget()
    elif e.widget == mood:
        mood_informational_frame.place_forget()
    elif e.widget == money:
        money_informational_frame.place_forget()
    elif e.widget == study:
        study_informational_frame.place_forget()
    elif e.widget == social:
        social_informational_frame.place_forget()


# This functions are used to progressively change the giveup button, to make sure that you are really restarting your
# progres.
def giveup():
    giveup_button.place_forget()
    giveup_button2.place(relx=0.915, y=5, height=38, anchor=N)

def giveup2():
    giveup_button2.place_forget()
    giveup_button3.place(relx=0.8647, y=5, height=38, anchor=N)

def giveup3():
    giveup_button3.place_forget()
    giveup_button4.place(relx=0.827, y=5, height=38, anchor=N)

def giveup4():
    giveup_button4.place_forget()
    giveup_button5.place(relx=0.886, y=5, height=38, anchor=N)

def giveup5():
    # This function is used to transition between the main menu and the game screen, which also resets all the values to
    # their original value so that you can play again.
    global count, move, count2, title, text, answers, user_input, social_value, health_value, study_value, \
        mood_value, money_value, day, date, event_music, gocounter, gameover, event_polaroid, event_image, \
        hover_original_image, hover_event_image, event_photo, challenge_events, events
    if count<36:
        if count==0:
            if day==50:
                frame_of_a_failure.place(relx=0.5, y=0, anchor=N, width=960)
                event_photo.unbind('<Enter>')
                event_photo.unbind('<Leave>')
            else:
                playsound("Elements/Audios/giveup.mp3", block=False)
                frame_of_a_failure.place(relx=0.5, y=0, anchor=N, width=960)
                event_photo.unbind('<Enter>')
                event_photo.unbind('<Leave>')
        move+=20
        frame_of_a_failure.configure(height=0+move)
        count+=1
        game.after(50, giveup5)
    else:
        giveup_button.place_forget()
        giveup_button2.place_forget()
        giveup_button3.place_forget()
        giveup_button4.place_forget()
        event_frame.place_forget()
        event_table.place_forget()
        text_frame.place_forget()
        date_text.place_forget()
        event_dialogue.place_forget()
        event_dialogue_scrollbar.place_forget()
        answer_entry.place_forget()
        stat_frame.place_forget()
        health_frame.place_forget()
        mood_frame.place_forget()
        money_frame.place_forget()
        study_frame.place_forget()
        social_frame.place_forget()
        informational_frame.place_forget()
        next_event_button.place_forget()
        minititle_frame.place_forget()
        black_frame.place_forget()
        name_frame.place_forget()
        minititle.place_forget()
        giveup_button.place_forget()
        event_photo.place_forget()
        giveup_button5.place_forget()
        answer_entry.delete(0, 'end')
        event_polaroid = 'Elements/Graphics/orientation.png'
        original_event = Image.open(event_polaroid)
        event_image = ImageTk.PhotoImage(original_event)
        hover_original_image = original_event.resize((410, 492))
        hover_event_image = ImageTk.PhotoImage(hover_original_image)
        events = [bangs_night, quiz, late, vape, group_work, free_day, bored, deadline, lecture, clothes]
        challenge_events = [exams, pep_talk, PE, Akwe, rent]
        event_photo.configure(image=event_image)

        day = 1
        user_input = ""
        title = ""
        text = """"""
        answers = []
        event_music = ''
        health_value = 5
        mood_value = 5
        money_value = 5
        study_value = 5
        social_value = 5
        gameover = 'no'
        gocounter = 0
        date = ['SUNDAY', 'MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY', 'SATURDAY', ]



        if count2<=10:
            if count2==0:
                loading.place(relx=0.5, rely=0.5, anchor=CENTER)
                flicker(game, loading, flicker2)
            count2+=1
            game.after(500, giveup5)
        else:
            loading.place_forget()
            frame_of_a_failure.place_forget()
            count2=0
            count=0
            move=0
            menu()


flicker1 = ['gray', 'black']
flicker2 = ['white', 'black']
def flicker(window,widget, list, color_index=0):
    # This function is used to flicker some parts dialogues in the game.
    try:
        widget.config(fg = list[color_index])
        window.after(500 , flicker,window, widget, list, 1 - color_index)
    except:
        pass


def quit():
    # This function is used when you are trying to exit the game while in the main window, this functions purpose is to
    # make sure that you didn't exit out of the window accidentally when clicking the exit window button.
    global screen_width, screen_height

    quit_height = 240
    quit_width = 320
    y = int((screen_height / 2) - (quit_height / 2) - 25)
    x = int((screen_width / 2) - (quit_width / 2) - 8)

    quit_game = Toplevel()
    quit_game.title('Quit Game')
    quit_game.iconbitmap("Elements/Graphics/upv.ico")
    quit_game.config(bg='black')
    quit_game.grab_set()
    quit_game.geometry(f"{quit_width}x{quit_height}+{x}+{y}")
    quit_game.minsize(quit_width, quit_height)
    quit_game.maxsize(quit_width, quit_height)

    quit_frame_shadow = Frame(quit_game, bg='#4b4b4b', width=310, height=190)
    quit_frame_shadow.place(relx=0.5, y=30, anchor=N)
    quit_frame = Frame(quit_game, bg='black', width=300, height=200, highlightthickness=4, highlightbackground='white')
    quit_frame.place(relx=0.5, y=15, anchor=N)

    frame1 = Frame(quit_game, bg='#286a34', width=275, height=6)
    frame1.place(relx=0.5, y=29, anchor=N)
    frame2 = Frame(quit_game, bg='#be3333', width=275, height=6)
    frame2.place(relx=0.5, y=39, anchor=N)
    frame3 = Frame(quit_game, bg='#286a34', width=275, height=6)
    frame3.place(relx=0.5, y=49, anchor=N)

    quit_text = Label(quit_game, text='Do you want to give up as an E-skolar?', font=("Small fonts", 20),
                      justify=CENTER, bg="black", fg="white",wraplength=300)
    quit_button = Button(quit_game, text="GIVE UP", command= lambda: sys.exit(), font=("Small fonts", 19),
                         justify=CENTER)
    cancel = Button(quit_game, text="GO BACK", command=lambda: quit_game.destroy(), font=("Small fonts",19),
                    justify=CENTER)

    quit_text.place(relx=0.5, y=58, anchor=N)
    quit_button.place(relx=0.25, y=138, anchor=N)
    cancel.place(relx=0.72, y=138, anchor=N)

def quit2():
    # This function redirects the exit window so that it will do the same thing as clicking the exit_window button.
    playsound('Elements/Audios/button.wav', block=False)
    game.after(400)
    quit()


# MAIN GAME LOOPS:
count = 0
count2 = 0
move = 0
    # These values are used to just make sure the codes in the system will run in a step by step process.

def game_intro():
    # This function is the animation for the introduction of the game and its creators.
    global count, move, background_image, background, count2, splash_background_image, splash_background
    if count < 10:
        move += 4

        background = background_image.resize((450 + move, 450 + move))
        splash_background_image = ImageTk.PhotoImage(background)
        splash_background.configure(image=splash_background_image)
        splash_background.place_configure(y=135 - (move / 2))

        count += 1
        splash.after(15, game_intro)
    elif count < 20:
        count2 += 4

        background = background_image.resize((490 - count2, 490 - count2))
        splash_background_image = ImageTk.PhotoImage(background)
        splash_background.configure(image=splash_background_image)
        splash_background.place_configure(y=115 + (count2 / 2))

        count += 1
        splash.after(15, game_intro)
    else:
        count = 0
        count2 = 0
        move = 0


def menu():
    # This function is the menu screen of the game and serves to place all widgets in it.
    try:
        game.unbind("<Key>")
        background.destroy()
        menu_text.destroy()
    except:
        pass

    menu_frame.place(relx=0.5, y=60, anchor=N)
    menu_frame_shadow.place(relx=0.5, y=70, anchor=N)
    main_title.place(relx=0.5, y=90, anchor=N)
    subtitle.place(relx=0.5, y=245, anchor=N)
    slowprint(game, subtitle, 'A UPV Student Text Survival Simulator using Tkinter for the Komsai Final Project', 50)

    game.after(4250, lambda: start.place(relx=0.5, y=350, anchor=N))
    game.after(4500, lambda: credit.place(relx=0.5, y=450, anchor=N))
    game.after(4750, lambda: exits.place(relx=0.5, y=550, anchor=N))

    start.configure(state=NORMAL)
    credit.configure(state=NORMAL)
    exits.configure(state=NORMAL)

    start.bind("<Enter>", while_hovering)
    start.bind("<Leave>", stop_hovering)

    credit.bind("<Enter>", while_hovering)
    credit.bind("<Leave>", stop_hovering)

    exits.bind("<Enter>", while_hovering)
    exits.bind("<Leave>", stop_hovering)

    copyright_text.place(relx=0.5, y=720, anchor=S)


def menu_intro():
    # This function is the animation for the intro of the game which slides in the oblation picture.
    global count, move, count2
    if count < 65:
        if count % 13 == 0:
            game.after(300)
            playsound('Elements/Audios/drag.mp3', block=False)

        move += 10

        background.place_configure(y=720 - move)
        menu_text.place_configure(y=1270 - move)

        count += 1
        game.after(50, menu_intro)
    else:
        winsound.PlaySound('Elements/Audios/Theme.wav', winsound.SND_FILENAME | winsound.SND_LOOP +
                           winsound.SND_ASYNC)

        count = 0
        move = 0

        flicker(game, menu_text, flicker1)
        game.bind("<Key>", lambda e: menu())


def transition_start():
    # This function is called after clicking the start button, and it transitions the menu to the game/prologue.
    global count, move

    if count < 94:
        if count == 0:
            start.unbind("<Enter>")
            start.unbind("<Leave>")
            start.config(font=("Small fonts", 25), width=18)
            credit.unbind("<Enter>")
            credit.unbind("<Leave>")
            exits.unbind("<Enter>")
            exits.unbind("<Leave>")
            start.configure(state=DISABLED)
            credit.configure(state=DISABLED)
            exits.configure(state=DISABLED)
            playsound('Elements/Audios/button.wav', block=False)
            game.after(400)

        move += 0.01

        menu_frame.place(relx=(0.50 + move))
        menu_frame_shadow.place(relx=(0.50 + move))
        start.place_configure(relx=(0.50 + move))
        credit.place_configure(relx=(0.50 + move))
        exits.place_configure(relx=(0.50 + move))
        main_title.place_configure(relx=(0.50 + move))
        subtitle.place_configure(relx=(0.50 + move))

        count += 1
        game.after(50, transition_start)
    else:
        start.place_forget()
        credit.place_forget()
        exits.place_forget()
        main_title.place_forget()
        subtitle.place_forget()

        count = 0
        move = 0

        main_game()


def transition_credit():
    # This function is called after clicking the credits button, and it transitions the menu to the credits, then it
    # slowly types in the credits of the game
    global count, move
    if count < 95:
        if count == 0:
            start.unbind("<Enter>")
            start.unbind("<Leave>")
            credit.unbind("<Enter>")
            credit.unbind("<Leave>")
            credit.config(font=("Small fonts", 25), width=18)
            exits.unbind("<Enter>")
            exits.unbind("<Leave>")
            start.configure(state=DISABLED)
            credit.configure(state=DISABLED)
            exits.configure(state=DISABLED)
            playsound('Elements/Audios/button.wav', block=False)
            game.after(500)

        move += 0.01

        menu_frame.place(relx=(0.50 - move))
        menu_frame_shadow.place(relx=(0.50 - move))
        start.place_configure(relx=(0.50 - move))
        credit.place_configure(relx=(0.50 - move))
        exits.place_configure(relx=(0.50 - move))
        main_title.place_configure(relx=(0.50 - move))
        subtitle.place_configure(relx=(0.50 - move))

        count += 1
        game.after(50, transition_credit)
    else:
        global count2
        if count2 <= 151:
            if count2 == 0:
                text_credits1.place(relx=0.5, y=65, anchor=N)
                slowprint(game, text_credits1, 'This game was made by these wonderful people:', 50)

            elif count2 == 46:
                keith.place(relx=0.3, y=125, anchor=N)
                keith_credits.place(relx=0.3, y=230, anchor=N)
                slowprint(game, keith_credits, 'Domingo, Keith Ashly', 50)

                eryl.place(relx=0.5, y=125, anchor=N)
                eryl_credits.place(relx=0.5, y=230, anchor=N)
                slowprint(game, eryl_credits, 'Aspera, Eryl', 50)

                mm.place(relx=0.7, y=125, anchor=N)
                mm_credits.place(relx=0.7, y=230, anchor=N)
                slowprint(game, mm_credits, 'Yap, Mae Maricar', 50)

            elif count2 == 67:
                text_credits2.place(relx=0.5, y=295, anchor=N)
                slowprint(game, text_credits2, 'The wonderful music playing is:', 50)

            elif count2 == 100:
                text_credits3.place(relx=0.5, y=330, anchor=N)
                slowprint(game, text_credits3, '“UP Naming Mahal 8-bit Arrangement” by Eric Beronio', 50)

            count2 += 1
            game.after(50, transition_credit)
        else:
            back.place(relx=0.5, y=550, anchor=N)
            back.configure(state=NORMAL)

            count = 0
            count2 = 0
            move = 0


def transition_menu():
    # This function is called after clicking the back to menu button, and it transitions the credits to the menu.
    global count, move
    if count < 95:
        if count == 0:
            back.configure(state=DISABLED)
            back.unbind("<Enter>")
            back.unbind("<Leave>")
            back.config(font=("Small fonts", 25), width=18)
            playsound('Elements/Audios/button.wav', block=False)
            game.after(500)

        move += 0.01

        menu_frame.place(relx=(0.50 - 0.95 + move))
        menu_frame_shadow.place(relx=(0.50 - 0.95 + move))
        start.place_configure(relx=(0.50 - 0.95 + move))
        credit.place_configure(relx=(0.50 - 0.95 + move))
        exits.place_configure(relx=(0.50 - 0.95 + move))
        main_title.place_configure(relx=(0.50 - 0.95 + move))
        subtitle.place_configure(relx=(0.50 - 0.95 + move))

        text_credits1.place_configure(relx=(0.50 + move))
        keith.place_configure(relx=(0.30 + move))
        keith_credits.place_configure(relx=(0.30 + move))
        eryl.place_configure(relx=(0.50 + move))
        eryl_credits.place_configure(relx=(0.50 + move))
        mm.place_configure(relx=(0.70 + move))
        mm_credits.place_configure(relx=(0.70 + move))
        text_credits2.place_configure(relx=(0.50 + move))
        text_credits3.place_configure(relx=(0.50 + move))
        back.place_configure(relx=(0.50 + move))

        count += 1
        game.after(50, transition_menu)
    else:
        text_credits1.place_forget()
        keith.place_forget()
        keith_credits.place_forget()
        eryl.place_forget()
        eryl_credits.place_forget()
        mm.place_forget()
        mm_credits.place_forget()
        text_credits2.place_forget()
        text_credits3.place_forget()
        back.place_forget()

        start.bind("<Enter>", while_hovering)
        start.bind("<Leave>", stop_hovering)
        credit.bind("<Enter>", while_hovering)
        credit.bind("<Leave>", stop_hovering)
        exits.bind("<Enter>", while_hovering)
        exits.bind("<Leave>", stop_hovering)

        start.configure(state=NORMAL)
        credit.configure(state=NORMAL)
        exits.configure(state=NORMAL)

        count = 0
        move = 0


#MAIN GAME VALUES:
day=1
user_input=""
title= ""
text=""""""
event_music=''
event_polaroid=''
answers=[]
health_value = 5
mood_value = 5
money_value = 5
study_value = 5
social_value = 5
date = ['SUNDAY','MONDAY','TUESDAY','WEDNESDAY','THURSDAY','FRIDAY','SATURDAY',]


sfx_list=['1','2','3','4','5']


#ONE TIME ONLY EVENTS:
# This events will change the values in the game, but will only appear once.
def orientation():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, money_value, \
        event_music, event_polaroid
    title = "Orientation"
    text = """The orientation just finished, what are you going to do?

 a) Make New Friends.
 b) Check out the Gym.
 c) Study in Advance.
 d) Sleep.
 e) Ask Parents for Money."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/orientation.png'
    answers = ["A", "B", "C", "D", "E"]
    if user_input == 'A':
        social_value += 2
    elif user_input == 'B':
        health_value += 2
    elif user_input == 'C':
        study_value += 2
    elif user_input == 'D':
        mood_value += 2
    elif user_input == 'E':
        money_value += 2

def org_fair():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, money_value, events, \
        event_music, event_polaroid
    title = "Org Fair"
    text = """Org Fair 

 a) Join a Sports Org.
 b) Join a Fraternity/Sorority.
 c) Be active in your Acad Org.
 d) Don’t join any Organization."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/fair.png'
    answers = ["A", "B", "C", "D"]
    if user_input == 'A':
        health_value += 1
        study_value -= 1
    elif user_input == 'B':
        social_value += 1
        health_value -= 1
    elif user_input == 'C':
        study_value += 2
        money_value -= 1
        mood_value -= 1
    elif user_input == 'D':
        social_value -= 2
        study_value += 1
        mood_value += 1

def upbeat():
    global title, text, answers, user_input, social_value, mood_value, money_value, events, event_music, event_polaroid
    title = "UPbeat"
    text = """Finally, the famous merch store, UPbeat arrives at the campus, you better buy something!

 a) Of course, buy some official merch.
 b) Treat your friends to some merch instead.
 c) Don’t buy and just save up."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/upbeat.png'
    answers = ["A", "B", "C"]
    if user_input == 'A':
        money_value -= 1
        mood_value += 1
    elif user_input == 'B':
        money_value -= 1
        social_value += 1
    elif user_input == 'C':
        money_value += 2

def birthday():
    global title, text, answers, user_input, social_value, health_value, mood_value, money_value, events, event_music, \
        event_polaroid
    title = "Birthday"
    text = """It’s your Birthday today, what do you think is your gift?

 a) Money only.
 b) Party funds.
 c) Paracetamol?
 d) God is my gift."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/bday.png'
    answers = ["A", "B", "C", "D"]
    if user_input == 'A':
        social_value -= 1
        money_value += 3
        mood_value -= 1
    elif user_input == 'B':
        money_value += 1
        mood_value += 1
        social_value += 1
    elif user_input == 'C':
        health_value += 3
        mood_value -= 1
    elif user_input == 'D':
        health_value += 2
        mood_value -= 1

def lantern_parade():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, events, event_music, \
        event_polaroid
    title = "Lantern Parade"
    text = """It’s the Christmas season, there will be a Lantern Parade, well, your decision still.

 a) Join the Parade.
 b) Be absent and just study.
 c) Go to Bangs instead."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/lantern.png'
    answers = ["A", "B", "C"]
    if user_input == 'A':
        social_value += 1
        mood_value += 1
        health_value += 1
    elif user_input == 'B':
        study_value += 2
        social_value -= 1
    elif user_input == 'C':
        social_value += 2
        health_value -= 1


#RANDOM EVENTS:
# This events will change the values in the game and will be randomized to appear constantly.
def bangs_night():
    global title, text, answers, user_input, social_value, health_value, study_value, money_value, event_music, \
        event_polaroid
    title = 'Bangs Night'
    text = """Your friend invited you to go to bangs.

 a) You go with him and have fun.
 b) Reject, you gotta study."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/bangs.png'
    answers = ["A", "B"]
    if user_input == 'A':
        social_value += 2
        health_value -= 1
        money_value -= 1
    elif user_input == 'B':
        health_value += 1
        social_value -= 1
        study_value += 1

def quiz():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, event_music, \
        event_polaroid
    title = "Quiz"
    text = """You have a quiz tomorrow, what do you now?

 a) You study tomorrow.
 b) Pull an allnighter.
 c) Studying for a quiz is just doubting your abilities .
 d) In the Name of the Father and of the Son and of the Holy Spirit."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/quiz.png'
    answers = ["A", "B", "C", "D", ]
    if user_input == 'A':
        study_value += 1
    elif user_input == 'B':
        study_value += 2
        mood_value -= 1
        health_value -= 1
    elif user_input == 'C':
        study_value -= 3
        mood_value += 1
        health_value += 1
        social_value += 1
    elif user_input == 'D':
        study_value -= 1

def late():
    global title, text, answers, user_input, health_value, study_value, mood_value, money_value, event_music, \
        event_polaroid
    title = "Late"
    text = """Your alarm or probably your roommate failed you and you woke up late, what now?

 a) Walk to class.
 b) Ride the Tricycle.
 c) Skip Class."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/late.png'
    answers = ["A", "B", "C"]
    if user_input == 'A':
        health_value += 1
        money_value += 1
        study_value -= 1
    elif user_input == 'B':
        money_value -= 1
        study_value += 1
    elif user_input == 'C':
        mood_value += 1
        study_value -= 2
        health_value += 1

def vape():
    global title, text, answers, user_input, social_value, health_value, mood_value, event_music, \
        event_polaroid
    title = "Vape"
    text = """Your friend asked you to vape and that's about it.

 a) You take a sip.
 b) Reject.
 c) You prefer having a cigarette."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/vape.png'
    answers = ["A", "B", "C"]
    if user_input == 'A':
        health_value -= 1
        mood_value += 1
    elif user_input == 'B':
        health_value += 1
        mood_value -= 1
    elif user_input == 'C':
        mood_value += 1
        health_value -= 2
        social_value += 1

def group_work():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, event_music, \
        event_polaroid
    title = "Groupwork"
    text = """You teacher gave you a groupwork, that you need to do ASAP, what will you be doing?.

 a) Contribute to the group work.
 b) Solo the shit out of it. 
 c) Sleep."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/groupwork.png'
    answers = ["A", "B", "C"]
    if user_input == 'A':
        social_value += 1
        study_value += 1
    elif user_input == 'B':
        study_value += 2
        health_value -= 1
        social_value -= 1
    elif user_input == 'C':
        mood_value += 1
        study_value -= 2
        social_value -= 1
        health_value += 1

def free_day():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, money_value, \
        event_music, event_polaroid
    title = "Free day"
    text = """Lucky, you don't have any activities for today, enjoy it while it lasts.

 a) Study.
 b) Go to bangs.
 c) Sleep.
 d) Gym.
 e) Do part-time work."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/free.png'
    answers = ["A", "B", "C", "D", "E"]
    if user_input == 'A':
        study_value += 1
    elif user_input == 'B':
        social_value += 1
    elif user_input == 'C':
        mood_value += 1
    elif user_input == 'D':
        health_value += 1
    elif user_input == 'E':
        money_value += 1

def bored():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, money_value, \
        event_music, event_polaroid
    title = "Bored"
    text = """You got bored in your room so you tried to do stuff in your social media, what do you do?

 a) Sell some of your belongings in the community.
 b) Waste time scrolling through the freedom wall.
 c) I don’t need social media, i’ll gym instead."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/bored.png'
    answers = ["A", "B", "C"]
    if user_input == 'A':
        mood_value -= 1
        money_value += 2
    elif user_input == 'B':
        mood_value += 1
        study_value -= 1
    elif user_input == 'C':
        health_value += 1
        social_value -= 1

def deadline():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, event_music, \
        event_polaroid
    title = "Deadline"
    text = """WARNING! The deadline is tomorrow in your assignment, better do something quick.

 a) Pass on time.
 b) What assignment?
 c) Ask your friend for answers."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/deadline.png'
    answers = ["A", "B", "C"]
    if user_input == 'A':
        study_value += 1
        health_value -= 1
    elif user_input == 'B':
        mood_value += 1
        study_value -= 1
        health_value += 1
    elif user_input == 'C':
        study_value -= 1
        social_value += 1

def lecture():
    global title, text, answers, user_input, health_value, study_value, mood_value, event_music, event_polaroid
    title = "Lecture"
    text = """Your teacher gave you a recorded lecture, so you gonna watching it?

 a) Might as well watch it.
 b) What Lecture?
 c) Sleep."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/lecture.png'
    answers = ["A", "B", "C"]
    if user_input == 'A':
        study_value += 1
        mood_value -= 1
    elif user_input == 'B':
        mood_value += 1
        study_value -= 1
    elif user_input == 'C':
        study_value -= 1
        health_value += 1

def clothes():
    global title, text, answers, user_input, social_value, mood_value, money_value, event_music, event_polaroid
    title = "Clothes"
    text = """Your friends told you your clothes look shit, you going to do something about it?

 a) Buy new clothes.
 b) Who dafuq cares?
 c) Get OFFENDED.
 d) Laugh it out."""
    event_music = f'Elements/Audios/sfx{random.choice(sfx_list)}.mp3'
    event_polaroid = 'Elements/Graphics/clothes.png'
    answers = ["A", "B", "C", "D"]
    if user_input == 'A':
        social_value += 1
        mood_value += 1
        money_value -= 2
    elif user_input == 'B':
        mood_value += 1
        money_value += 1
        social_value -= 2
    elif user_input == 'C':
        social_value -= 1
        mood_value -= 1
        money_value += 1
    elif user_input == 'D':
        social_value += 1
        money_value += 1


#BAD EVENTS
# This events will change the values in the game, but will only appear when your stats go below 4.
def burnout():
    global title, text, answers, user_input, social_value, health_value, mood_value, money_value, event_music,\
        event_polaroid
    title = "Burnout"
    text = """Looks like you got overloaded with school works there bud, regardless you need to work it's affecting you 
in more ways than one.

 a) I just can't anymore. 
 b) Let's get up and start working.
 c) Can't I just get answers from my classmates?"""
    event_music = 'Elements/Audios/bad_events.mp3'
    event_polaroid = 'Elements/Graphics/burnout.png'
    answers = ["A", "B", "C"]
    if user_input in answers:
        for i in range(3):
            value=random.randint(1,100)
            if value <= 25:
                social_value-=1
            elif 25 < value <= 50:
                health_value-=1
            elif 50 < value <= 75:
                mood_value-=1
            elif 75 < value <= 100:
                money_value-=1

def sickness():
    global title, text, answers, user_input, social_value, study_value, mood_value, money_value, event_music, \
        event_polaroid
    title = "Sickness"
    text = """Do you want to die early? You're not even making an effort to take care of your health.

 a) What are meds for?
 b) I really need to fix my unhealthy lifestyle.
 c) I feel like shit"""
    event_music = 'Elements/Audios/bad_events.mp3'
    event_polaroid = 'Elements/Graphics/sickness.png'
    answers = ["A", "B", "C"]
    if user_input in answers:
        for i in range(3):
            value = random.randint(1, 100)
            if value <= 25:
                social_value -= 1
            elif 25 < value <= 50:
                study_value -= 1
            elif 50 < value <= 75:
                mood_value -= 1
            elif 75 < value <= 100:
                money_value -= 1

def debt():
    global title, text, answers, user_input, social_value, study_value, mood_value, health_value, event_music, \
        event_polaroid
    title = "Debt"
    text = """How impulsive of a spender can you be? Is your money unlimited?

 a) I guess I need to do part-time.
 b) I can just ask my parents for more.
 c) What's the point of having money if you don't spend it?"""
    event_music = 'Elements/Audios/bad_events.mp3'
    event_polaroid = 'Elements/Graphics/debt.png'
    answers = ["A", "B", "C"]
    if user_input in answers:
        for i in range(3):
            value = random.randint(1, 100)
            if value <= 25:
                social_value -= 1
            elif 25 < value <= 50:
                study_value -= 1
            elif 50 < value <= 75:
                mood_value -= 1
            elif 75 < value <= 100:
                health_value -= 1

def outcast():
    global title, text, answers, user_input, money_value, study_value, mood_value, health_value, event_music, \
        event_polaroid
    title = "Outcast"
    text = """You got zero social skills. You don't even have a single friend. That's just sad.

 a) All I need is my anime waifu.
 b) uwu.
 c) I guess I'm just built different."""
    event_music = 'Elements/Audios/bad_events.mp3'
    event_polaroid = 'Elements/Graphics/outcast.png'
    answers = ["A", "B", "C"]
    if user_input in answers:
        for i in range(3):
            value = random.randint(1, 100)
            if value <= 25:
                money_value -= 1
            elif 25 < value <= 50:
                study_value -= 1
            elif 50 < value <= 75:
                mood_value -= 1
            elif 75 < value <= 100:
                health_value -= 1

def depression():
    global title, text, answers, user_input, money_value, study_value, social_value, health_value, event_music, \
        event_polaroid
    title = "Depression"
    text = """You developed depression due to having low mood stat. Your feelings are valid.

 a) I don't want to live anymore.
 b) Depression is just an illusion.
 c) Time to make a comeback!"""
    event_music = 'Elements/Audios/bad_events.mp3'
    event_polaroid = 'Elements/Graphics/depression.png'
    answers = ["A", "B", "C"]
    if user_input in answers:
        for i in range(3):
            value = random.randint(1, 100)
            if value <= 25:
                money_value -= 1
            elif 25 < value <= 50:
                study_value -= 1
            elif 50 < value <= 75:
                social_value -= 1
            elif 75 < value <= 100:
                health_value -= 1


# STAT BLOCKER EVENTS:
# This events will decrease one specific stat when it reaches maximum value.
def five_head():
    global title, text, answers, user_input, study_value, event_music, event_polaroid
    title = "Five Head"
    text = """After having no difficulty in your studies, you chose to chill the f**k out but well would you look at 
that, you missed some assignments.

 a) Bummer, deserved I guess. 
 b) Ma'am extend deadline please."""
    event_music = 'Elements/Audios/stat_blocker_events.mp3'
    event_polaroid = 'Elements/Graphics/fivehead.png'
    answers = ["A", "B"]
    if user_input in answers:
        study_value -= 4

def gym_rat():
    global title, text, answers, user_input, health_value, event_music, event_polaroid
    title = "Gym Rat"
    text = """You prioritize gym too much to the point that it affected everything in your life.

 a) Health is wealth.
 b) I compare myself to bodybuilders 10 years older than me on steroids."""
    event_music = 'Elements/Audios/stat_blocker_events.mp3'
    event_polaroid = 'Elements/Graphics/gym.png'
    answers = ["A", "B"]
    if user_input in answers:
        health_value -= 4

def party_time():
    global title, text, answers, user_input, money_value, event_music, event_polaroid
    title = "Party Time"
    text = """You bought your friends unli-tower in bangs until you had no money left.

 a) I had a great time!
 b) Gotta find ways to earn money."""
    event_music = 'Elements/Audios/stat_blocker_events.mp3'
    event_polaroid = 'Elements/Graphics/party.png'
    answers = ["A", "B"]
    if user_input in answers:
        money_value -= 4

def social_butterfly():
    global title, text, answers, user_input, social_value, event_music, event_polaroid
    title = "Butterfly"
    text = """After getting too popular bad rumors about you started to spread through the UPV Freedom Wall.

 a) Fake friends! Uggghh.
 b) Meh, don't care."""
    event_music = 'Elements/Audios/stat_blocker_events.mp3'
    event_polaroid = 'Elements/Graphics/butterfly.png'
    answers = ["A", "B"]
    if user_input in answers:
        social_value -= 4

def reality_check():
    global title, text, answers, user_input, mood_value, event_music, event_polaroid
    title = "Reality Check"
    text = """You got a bit too hyper in bangs and drank a lot, after all that happiness you snap back to reality.

 a) This feels just like post-nut clarity.
 b) Why am I here? What is my purpose? What is life?"""
    event_music = 'Elements/Audios/stat_blocker_events.mp3'
    event_polaroid = 'Elements/Graphics/reality.png'
    answers = ["A", "B"]
    if user_input in answers:
        mood_value -= 4


# CHALLENGER EVENTS:
# This events will appear every 10 days and will challenge one specific stat, which will either result in a decrease
# or an increase in all other stats.
def exams():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, money_value, \
        event_music, event_polaroid, challenge_events
    title = "Exams Day"
    text = """Let us see if you were able to balance your "Studies" well enough, if you haven't then you better pray, 
for you will surely need it.

 a) Let's do this!
 b) Manifesting for that uno!
 c) Our Father, Who art in..."""
    event_music = 'Elements/Audios/challenge.mp3'
    event_polaroid = 'Elements/Graphics/exam.png'
    answers = ["A", "B", "C"]
    if user_input in answers:
        if random.randint(1, 100) <= (study_value * 10):
            slowtext(game, event_dialogue, "Looks like at least its barely passing", 5)
            playsound('Elements/Audios/challenge_won.mp3')
            study_value = 5
            health_value += 2
            social_value += 2
            mood_value += 2
            money_value += 2
        else:
            slowtext(game, event_dialogue, '"5.0", the bigger the better imma right?', 5)
            playsound('Elements/Audios/challenge_lose.mp3')
            study_value = 5
            health_value -= 2
            social_value -= 2
            mood_value -= 2
            money_value -= 2
        challenge_events.remove(exams)


def pep_talk():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, money_value, \
        event_music, event_polaroid, challenge_events
    title = "PEP Talk"
    text = """Let us see if you were able to balance your "Mood" well enough, if you haven't then you better pray, 
 for you will surely need it.

 a) I got that rock-hard mindset!
 b) Damn! I'm depressed and have anxiety.
 c) Maybe this PEP talk will help..."""
    event_music = 'Elements/Audios/challenge.mp3'
    event_polaroid = 'Elements/Graphics/pep.png'
    answers = ["A", "B", "C"]
    if user_input in answers:
        if random.randint(1, 100) <= (mood_value * 10):
            slowtext(game, event_dialogue, "You're happy and you know it!", 5)
            playsound('Elements/Audios/challenge_won.mp3')
            mood_value = 5
            health_value += 2
            social_value += 2
            study_value += 2
            money_value += 2
        else:
            slowtext(game, event_dialogue, "I know, but don't use that rope.", 5)
            playsound('Elements/Audios/challenge_lose.mp3')
            mood_value = 5
            health_value -= 2
            social_value -= 2
            study_value -= 2
            money_value -= 2
        challenge_events.remove(pep_talk)

def PE():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, money_value, \
        event_music, event_polaroid, challenge_events
    title = "PE Day"
    text = """Let us see if you were able to balance your "Health" well enough, if you haven't then you better pray, 
 for you will surely need it.

 a) Easy, I go to the gym everyday.
 b) What's the point? It's not even related to our course.
 c) A healthy diet is the key..."""
    event_music = 'Elements/Audios/challenge.mp3'
    event_polaroid = 'Elements/Graphics/peday.png'
    answers = ["A", "B", "C"]
    if user_input in answers:
        if random.randint(1, 100) <= (health_value * 10):
            slowtext(game, event_dialogue, "Looks like we know who's a gym rat now.", 5)
            playsound('Elements/Audios/challenge_won.mp3')
            health_value = 5
            mood_value += 2
            social_value += 2
            study_value += 2
            money_value += 2

        else:
            slowtext(game, event_dialogue, "That was quick, your tired already?", 5)
            playsound('Elements/Audios/challenge_lose.mp3')
            health_value = 5
            mood_value -= 2
            social_value -= 2
            study_value -= 2
            money_value -= 2
        challenge_events.remove(PE)

def Akwe():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, money_value, \
        event_music, event_polaroid,challenge_events
    title = "Akwe Party"
    text = """Let us see if you were able to balance your "Social" stat well enough, if you haven't then you better 
 pray, for you will surely need it.

 a) But I'm introverted.
 b) Nah bro, I won't attend.
 c) WOOHOO! Let's parteeeeyyyyy!..."""
    event_music = 'Elements/Audios/challenge.mp3'
    event_polaroid = 'Elements/Graphics/akwe.png'
    answers = ["A", "B", "C"]
    if user_input in answers:
        if random.randint(1, 100) <= (social_value * 10):
            slowtext(game, event_dialogue, "Someone's a social butterfly.", 5)
            playsound('Elements/Audios/challenge_won.mp3')
            social_value = 5
            mood_value += 2
            health_value += 2
            study_value += 2
            money_value += 2

        else:
            slowtext(game, event_dialogue, "How do you not get acquaintances in an acquaintance party...", 5)
            playsound('Elements/Audios/challenge_lose.mp3')
            social_value = 5
            mood_value -= 2
            health_value -= 2
            study_value -= 2
            money_value -= 2
        challenge_events.remove(Akwe)

def rent():
    global title, text, answers, user_input, social_value, health_value, study_value, mood_value, money_value, \
        event_music, event_polaroid, challenge_events
    title = "Rent"
    text = """Let us see if you were able to balance your "Finance" stat well enough, if you haven't then you better
 pray, for you will surely need it.

 a) I guess I'll be homeless.
 b) My parents pay the rent.
 c) What rent? I live nearby..."""
    event_music = 'Elements/Audios/challenge.mp3'
    event_polaroid = 'Elements/Graphics/rent.png'
    answers = ["A", "B", "C"]
    if user_input in answers:
        if random.randint(1, 100) <= (money_value * 10):
            slowtext(game, event_dialogue, "Guess you were able to pay then", 5)
            playsound('Elements/Audios/challenge_won.mp3')
            money_value = 5
            mood_value += 2
            health_value += 2
            study_value += 2
            social_value += 2

        else:
            slowtext(game, event_dialogue, "Better pay next time or you're getting kicked out.", 5)
            playsound('Elements/Audios/challenge_lose.mp3')
            money_value = 5
            mood_value -= 2
            health_value -= 2
            study_value -= 2
            social_value -= 2
        challenge_events.remove(rent)

#GAME OVER EVENT:
# This events will activate when the user gets the game over value to 'yes'.
def game_over():
    global title, text, answers, event_music, event_polaroid
    title = "..."
    text = """Welp looks like you didn't survive
    

 a) NNNNOOOOOOO!!!!
 b) Time to shift I guess.
 c) Where's the rope at?."""
    event_music = 'Elements/Audios/gameover.mp3'
    event_polaroid = 'Elements/Graphics/gameover.png'
    answers = ["A", "B", "C"]

gameover='no'
gocounter=0
def game_over_counter():
    # This function rolls the random module and checks to see if your next event will be a game over by checking the
    # number of stats below or equal to 4.
    global social_value, health_value, study_value, mood_value, money_value, gocounter, gameover
    if health_value <= 3:
        gocounter+=1
    if mood_value <= 3:
        gocounter+=1
    if money_value <= 3:
        gocounter+=1
    if study_value <= 3:
        gocounter+=1
    if social_value <= 3:
        gocounter+=1
    if (gocounter > 0) and (random.randint(1,100) <= (5*gocounter)):
        gameover='yes'
    else:
        gocounter=0
        gameover='no'


#WIN EVENT:
# This events will activate when the user has reached day 50, which constitutes as the win.
def semester():
    global title, text, answers, event_music, event_polaroid
    title = "Congratulations!"
    text = """You survived!
    

 a) Hell yeah!
 b) Can I still shift?
 c) Amen to that."""
    event_music='Elements/Audios/semester.mp3'
    event_polaroid = 'Elements/Graphics/semester.png'
    answers = ["A", "B", "C"]


# These lists serves to roll the random module to see what will be your events on selected days.
challenge_events = [exams,pep_talk, PE, Akwe, rent]
random_challenge = random.choice(challenge_events)

events=[bangs_night, quiz, late, vape, group_work, free_day, bored, deadline, lecture, clothes]
random_events=random.choice(events)

def event_caller():
    # This function serves to give the values respective to the event specifically picked or by the random module.
    global day, social_value, health_value, study_value, mood_value, money_value, random_event_roll
    game_over_counter()
    if day==50:
        return semester()
    elif gameover=='yes':
        return game_over()
    elif day==15:
        return org_fair()
    elif day==25:
        return upbeat()
    elif day==35:
        return lantern_parade()
    elif day==45:
        return birthday()
    elif day%10 == 0:
        return random_challenge()
    elif health_value == 10:
        return gym_rat()
    elif mood_value == 10:
        return reality_check()
    elif money_value == 10:
        return party_time()
    elif study_value == 10:
        return five_head()
    elif social_value == 10:
        return social_butterfly()
    else:
        return random_events()

# List of the only applicable answers
possible_answers = ["A", "B", "C", "D", "E"]

def processing_input():
    # This function gets your input and checks if it's in the answer lists of the events and if so then it changes the
    # stats based on your choice; This will also check if your answer is in the possible answers, and will warn you if
    # it is not.
    global answers, user_input, social_value, health_value, study_value, mood_value, money_value
    user_input = answer_entry.get().title().strip()
    if user_input in possible_answers:
        if user_input in answers:
            if day==1:
                orientation()
                next_event()
            elif day==50:
                semester()
                giveup5()
            elif gameover == 'yes':
                game_over()
                giveup5()
            elif day == 15:
                org_fair()
                next_event()
            elif day == 25:
                upbeat()
                next_event()
            elif day == 35:
                lantern_parade()
                next_event()
            elif day == 45:
                birthday()
                next_event()
            elif day%10==0:
                random_challenge()
                next_event()
            elif health_value == 10:
                gym_rat()
                next_event()
            elif mood_value == 10:
                reality_check()
                next_event()
            elif money_value == 10:
                party_time()
                next_event()
            elif study_value == 10:
                five_head()
                next_event()
            elif social_value == 10:
                social_butterfly()
                next_event()
            else:
                random_events()
                next_event()
        else:
            invalid_frame.place(relx=0.734375, y=580, anchor=N, width=390)
            game.after(3000, lambda: invalid_frame.place_forget())
    else:
        invalid_frame.place(relx=0.734375, y=580, anchor=N, width=390)
        game.after(3000, lambda: invalid_frame.place_forget())


def next_event():
    # This function serves to check the new values given by the events and will configure the labels to show it, it will
    # also where the new event will be selected and it also acts as the animation for the exit of the events.
    global count, move, original_event, event_image, hover_original_image, hover_event_image, day, random_events, \
        social_value, health_value, study_value, mood_value, money_value, user_input, random_challenge

    if count < 72:
        if count==0:
            user_input = ""
            giveup_button5.configure(state=DISABLED)

            random_events = random.choice(events)

            next_event_button.configure(state=DISABLED)
            next_event_button.unbind("<Enter>")
            next_event_button.unbind("<Leave>")
            next_event_button.configure(font=("Small fonts", 20))
            event_photo.unbind("<Enter>")
            event_photo.unbind("<Leave>")
            answer_entry.config(state='disabled')

        move += 10

        event_photo.place_configure(y=(100 + move))

        count += 1
        game.after(30, next_event)
    else:
        if health_value>=10:
            health_value=10
        if mood_value>=10:
            mood_value=10
        if money_value>=10:
            money_value=10
        if study_value>=10:
            study_value=10
        if social_value>=10:
            social_value=10

        if health_value<=1:
            health_value=1
        if mood_value<=1:
            mood_value=1
        if money_value<=1:
            money_value=1
        if study_value<=1:
            study_value=1
        if social_value<=1:
            social_value=1

        if health_value <= 4 and sickness not in events:
            events.append(sickness)
            events.append(sickness)
        elif health_value > 4 and sickness in events:
            events.remove(sickness)
            events.remove(sickness)
        if mood_value <= 4 and depression not in events:
            events.append(depression)
            events.append(depression)
        elif mood_value > 4 and depression in events:
            events.remove(depression)
            events.remove(depression)
        if money_value <= 4 and debt not in events:
            events.append(debt)
            events.append(debt)
        elif money_value > 4 and debt in events:
            events.remove(debt)
            events.remove(debt)
        if study_value <= 4 and burnout not in events:
            events.append(burnout)
            events.append(burnout)
        elif study_value > 4 and burnout in events:
            events.remove(burnout)
            events.remove(burnout)
        if social_value <= 4 and outcast not in events:
            events.append(outcast)
            events.append(outcast)
        elif social_value > 4 and outcast in events:
            events.remove(outcast)
            events.remove(outcast)

        health_text.configure(text=health_value)
        mood_text.configure(text=mood_value)
        money_text.configure(text=money_value)
        study_text.configure(text=study_value)
        social_text.configure(text=social_value)

        day += 1

        event_caller()

        event_photo.place_forget()
        original_event = Image.open(event_polaroid)
        event_image = ImageTk.PhotoImage(original_event)
        hover_original_image = original_event.resize((410, 492))
        hover_event_image = ImageTk.PhotoImage(hover_original_image)
        event_photo.configure(image=event_image)

        slowtext(game, event_dialogue, text, 5)
        slowprint(game, event_name, f"{title}", 100)

        answer_entry.config(state='normal')
        answer_entry.delete(0, 'end')

        date_text.configure(text='')
        slowprint(game, date_text, f'DAY {day}: {date[day%7]}', 100 )

        count = 0
        move = 0

        event_transition()


def event_transition():
    # This function serves as the waiting point of the actual game loop, this is where the animation for the entrance
    # happens, this is where you will need to enter your input and it will then move to check your answer in another
    # function.
    global count, move, event_music
    if count < 57:
        if count==0:
            playsound(event_music, block=False)
            event_photo.place(relx=0.265625, y=-470, anchor=N)

        move += 10

        event_photo.place_configure(y=(-470 + move))

        count += 1
        game.after(30, event_transition)
    else:
        giveup_button5.configure(state=NORMAL)
        giveup_button.configure(state=NORMAL)
        next_event_button.configure(state=NORMAL)

        next_event_button.bind("<Enter>", while_hovering)
        next_event_button.bind("<Leave>", stop_hovering)
        event_photo.bind("<Enter>", e_while_hovering)
        event_photo.bind("<Leave>", e_stop_hovering)

        count = 0
        move = 0
def main_game():
    # This function serves as the game screen and this is where all the widgets in the game that will be used are
    # placed, it also acts to make sure that the first event will always be the orientation.
    next_event_button.configure(state=DISABLED)
    giveup_button.configure(state=DISABLED)

    next_event_button.unbind("<Enter>")
    next_event_button.unbind("<Leave>")

    next_event_button.configure(font=("Small fonts", 20))

    event_frame.place(relx=0.265625, y=100, anchor=N)
    event_table.place(relx=0.265625, y=300, anchor=N)
    text_frame.place(relx=0.734375, y=100, anchor=N)
    date_text.place(x=509, y=55, anchor=NW)
    event_dialogue.place(x=510, y=100, height=316, width=378)
    event_dialogue_scrollbar.place(x=883, y=100, height=316)
    answer_entry.place(relx=0.676, y=420, anchor=N)
    stat_frame.place(relx=0.734375, y=461, anchor=N)
    health_frame.place(x=0, y=0)
    mood_frame.place(x=77, y=0)
    money_frame.place(x=153, y=0)
    study_frame.place(x=229, y=0)
    social_frame.place(x=306, y=0)
    informational_frame.place(relx=0.734375, y=580, anchor=N)
    next_event_button.place(relx=0.873, y=420, height=38, anchor=N)
    minititle_frame.place(relx=0.265625, y=0, anchor=N, width=390, height=100)
    black_frame.place(relx=0.265625, y=580, anchor=N, width=390, height=120)
    name_frame.place(relx=0.265625, y=580, anchor=N, width=390, height=66)
    minititle.place(relx=0.5, y=48, anchor=N)
    giveup_button.place(relx=0.923, y=5, height=38, anchor=N)

    orientation()

    health_text.configure(text=health_value)
    mood_text.configure(text=mood_value)
    money_text.configure(text=money_value)
    study_text.configure(text=study_value)
    social_text.configure(text=social_value)
    slowprint(game, date_text, f'DAY {day}: {date[day % 7]}', 100)
    slowprint(game, event_name, f"{title}", 100)
    slowtext(game, event_dialogue, text, 20)

    event_transition()

splash = Tk()
    # This window is the splash window which acts as an introduction on the developers of the game.

splash.protocol("WM_DELETE_WINDOW", lambda: sys.exit())

screen_height = splash.winfo_screenheight()
screen_width = splash.winfo_screenwidth()
application_height=720
application_width=960
y=int((screen_height/2)-(application_height/2)-25)
x=int((screen_width/2)-(application_width/2)-8)

splash.title("Group 7: Final Project")
splash.iconbitmap("Elements/Graphics/komsai.ico")

splash.geometry(f"{application_width}x{application_height}+{x}+{y}")
splash.resizable(False, False)

splash.configure(bg='black')

background_image = Image.open('Elements/Graphics/komsai.png')
background = background_image.resize((450, 450))
splash_background_image = ImageTk.PhotoImage(background)
splash_background = Label(splash, image=splash_background_image, bg="black")
splash_background.place(relx=0.5, y=135, anchor=N)

splash_frame=Frame(splash, width=534, height=144, bg='black', highlightbackground='white', highlightthickness=8)
splash_frame.place(relx=0.5, y=288, anchor=N)
splash_frame2=Frame(splash, width=534, height=128, bg='black')
splash_frame2.place(relx=0.5, y=296, anchor=N)

winsound.PlaySound('Elements/Audios/type.wav', winsound.SND_FILENAME | winsound.SND_ASYNC)
    # The background music that will loop throughout the game.
splash_text = Label(splash, text='', font=("Small fonts",40), bg="black", fg="white", wraplength=720)
splash_text.place(relx=0.5, rely=0.5, anchor=CENTER)
slowprint(splash,splash_text, 'Ang Nagiisang Tatlong Komsai presents', 120)


splash.after(5000, game_intro)
splash.after(5000, lambda: winsound.PlaySound('Elements/Audios/intro.wav', winsound.SND_FILENAME |
                                              winsound.SND_ASYNC))
splash.after(8000, lambda:splash.destroy())

splash.mainloop()

game = Tk()
    # This window is actual application where all the gaming and fun happens.


game.protocol("WM_DELETE_WINDOW", quit)

game.title("E-skolar ng Bayan")
game.iconbitmap("Elements/Graphics/upv.ico")

game.geometry(f"{application_width}x{application_height}+{x}+{y}")
game.resizable(False, False)

game.configure(bg="black")


#MENU INTRO:
oblation = Image.open(f'Elements/Graphics/{menu_photo()}.png')
oblation_resized = oblation.resize((500, 500))
background_image = ImageTk.PhotoImage(oblation_resized)
background = Label(game,image = background_image, bg="black", width=0, justify=CENTER)
background.place(relx=0.5, y=720, anchor=N)

menu_text = Label(game, text="[PRESS ANY KEY TO CONTINUE]", font=("Small fonts", 15, 'bold'), bg='black', fg='gray',
                  justify=CENTER)
menu_text.place(relx=0.5, y=1270, anchor=N)
menu_intro()

#MENU:
menu_frame_shadow = Frame(game,width=830, height=600, bg="#4b4b4b")
menu_frame = Frame(game,width=820, height=600, highlightbackground="white", highlightthickness=4, bg="black")

Eskolar = Image.open('Elements/Graphics/Title.png')
title_image = ImageTk.PhotoImage(Eskolar)
main_title = Label(game, image=title_image, bg='black')
subtitle = Label(game, text="", font=("Small fonts", 20), bg='black', fg="grey", wraplength=600, justify=CENTER)

start=Button(game, text="NEW GAME", command=transition_start, font=("Small fonts",25), justify=CENTER, width=18,
             disabledforeground='black')
credit=Button(game, text="CREDITS", command=transition_credit, font=("Small fonts",25), justify=CENTER, width=18,
              disabledforeground='black')
exits=Button(game, text="EXIT", command=quit2, font=("Small fonts",25), justify=CENTER, width=18,
             disabledforeground='black')


#CREDITS:
text_credits1 = Label(game, text='', font=("Small fonts", 15), justify=CENTER, bg="black", fg="white",wraplength=380)

keith_image = PhotoImage(file='Elements/Graphics/Domingo.png')
keith = Label(game, image=keith_image, bg="black", width=100, height=100)
keith_credits = Label(game, text='', font=("Small fonts", 15), justify=CENTER, bg="black", fg="white",wraplength=120)

eryl_image = PhotoImage(file='Elements/Graphics/Aspera.png')
eryl = Label(game, image=eryl_image, bg="black", width=100, height=100)
eryl_credits = Label(game, text='', font=("Small fonts", 15), justify=CENTER, bg="black", fg="white",wraplength=80)

mm_image = PhotoImage(file='Elements/Graphics/Yap.png')
mm = Label(game, image=mm_image, bg="black", width=100, height=100)
mm_credits = Label(game, text='', font=("Small fonts", 15), justify=CENTER, bg="black", fg="white",wraplength=100)

text_credits2 = Label(game, text='', font=("Small fonts", 15), justify=CENTER, bg="black", fg="white",wraplength=380)
text_credits3 = Label(game, text='', font=("Small fonts", 15), justify=CENTER, bg="black", fg="white",wraplength=380)

back = Button(game, text="BACK TO MENU", command=transition_menu, font=("Small fonts", 25), justify=CENTER,
                       width=18, disabledforeground='black')

#MAIN GAME:
event_frame = Frame(game,width=390, height=468, highlightbackground="gray", highlightthickness=5, bg="black")
event_table = Label(game, text="Events", font=("Small fonts", 40, 'bold'), bg="black", fg="gray", justify=CENTER)

text_frame = Frame(game,width=390, height=468, highlightbackground="white", highlightthickness=5, bg="black")

original_event = Image.open('Elements/Graphics/orientation.png')
event_image = ImageTk.PhotoImage(original_event)
hover_original_image = original_event.resize((410, 492))
hover_event_image = ImageTk.PhotoImage(hover_original_image)
event_photo = Label(game, image=event_image, bg="black")

date_text = Label(game, text='', font=("Small fonts", 25, 'bold'), bg="black", fg="white",
                  justify=LEFT)

event_dialogue = Text(game, wrap=WORD,font=("Small fonts", 20, 'bold'), bg="black", fg="white", highlightthickness=5,
                      highlightbackground='white', cursor="arrow")
event_dialogue_scrollbar = Scrollbar(game, bg='#286a34', activebackground='#286a34',highlightthickness=2,
                                     highlightbackground='#286a34', command=event_dialogue.yview)

answer_entry = Entry(game, width=16, font=("Small fonts", 20, 'bold'))

stat_frame =  Frame(game,width=390, height=108, highlightbackground="white", highlightthickness=5, bg="black")


health_frame = Frame(stat_frame,width=78, height=90, bg="black", padx=11, pady=2)
mood_frame = Frame(stat_frame,width=78, height=90, bg="black", padx=11, pady=2)
money_frame = Frame(stat_frame,width=78, height=90, bg="black", padx=11, pady=2)
study_frame = Frame(stat_frame,width=78, height=90, bg="black", padx=11, pady=2)
social_frame = Frame(stat_frame,width=78, height=90, bg="black", padx=11, pady=2)


health_text = Label(health_frame, text=health_value, font=("Small fonts", 20, 'bold'), bg="black", fg="white",
                    justify=CENTER)
health_text.pack()

mood_text = Label(mood_frame, text=mood_value, font=("Small fonts", 20, 'bold'), bg="black", fg="white",
                  justify=CENTER)
mood_text.pack()

money_text = Label(money_frame, text=money_value, font=("Small fonts", 20, 'bold'), bg="black", fg="white",
                   justify=CENTER)
money_text.pack()

study_text = Label(study_frame, text=study_value, font=("Small fonts", 20, 'bold'), bg="black", fg="white",
                   justify=CENTER)
study_text.pack()

social_text = Label(social_frame, text=social_value, font=("Small fonts", 20, 'bold'), bg="black", fg="white",
                    justify=CENTER)
social_text.pack()


original_health = Image.open('Elements/Graphics/health.png')
resized_original_health = original_health.resize((48, 48))
health_image = ImageTk.PhotoImage(resized_original_health)
health = Label(health_frame, image=health_image, bg="black")
health.pack()

original_mood = Image.open('Elements/Graphics/mood.png')
resized_original_mood = original_mood.resize((48, 48))
mood_image = ImageTk.PhotoImage(resized_original_mood)
mood = Label(mood_frame, image=mood_image, bg="black")
mood.pack()

original_money = Image.open('Elements/Graphics/money.png')
resized_original_money = original_money.resize((48, 48))
money_image = ImageTk.PhotoImage(resized_original_money)
money = Label(money_frame, image=money_image, bg="black")
money.pack()

original_study = Image.open('Elements/Graphics/study.png')
resized_original_study = original_study.resize((48, 48))
study_image = ImageTk.PhotoImage(resized_original_study)
study = Label(study_frame, image=study_image, bg="black")
study.pack()

original_social = Image.open('Elements/Graphics/social.png')
resized_original_social = original_social.resize((48, 48))
social_image = ImageTk.PhotoImage(resized_original_social)
social= Label(social_frame, image=social_image, bg="black")
social.pack()


health.bind("<Enter>", s_while_hovering)
health.bind("<Leave>", s_stop_hovering)

mood.bind("<Enter>", s_while_hovering)
mood.bind("<Leave>", s_stop_hovering)

money.bind("<Enter>", s_while_hovering)
money.bind("<Leave>", s_stop_hovering)

study.bind("<Enter>", s_while_hovering)
study.bind("<Leave>", s_stop_hovering)

social.bind("<Enter>", s_while_hovering)
social.bind("<Leave>", s_stop_hovering)

informational_frame = Frame(game,width=390, height=66, highlightbackground="gray", highlightthickness=5, bg="black")

invalid_frame = Frame(game, bg="gray")
invalid_frame_text = Label(invalid_frame, text='Please Input a Valid Answer.', font=("Small fonts", 20, 'bold'),
                           bg="gray", fg="black", justify=CENTER, pady=12)
invalid_frame_text.pack()


health_informational_frame = Frame(game, bg="#b3121a")
mood_informational_frame = Frame(game, bg="#40571a")
money_informational_frame = Frame(game, bg="#363636")
study_informational_frame = Frame(game, bg="#0049ad")
social_informational_frame = Frame(game, bg="#f09c1f")

health_informational_frame_text = Label(health_informational_frame, text='"Health"\nThy Well Being.',
                                        font=("Small fonts", 20, 'bold'), bg="#b3121a", fg="white", justify=CENTER)
mood_informational_frame_text = Label(mood_informational_frame, text='"Mood"\nThy Mind & Happiness.',
                                      font=("Small fonts", 20, 'bold'), bg="#40571a", fg="white", justify=CENTER)
money_informational_frame_text = Label(money_informational_frame, text='"Money"\nThy Financial Status',
                                       font=("Small fonts", 20, 'bold'), bg="#363636", fg="white", justify=CENTER)
study_informational_frame_text = Label(study_informational_frame, text='"Studies"\nThy Skill & Understanding',
                                       font=("Small fonts", 20, 'bold'), bg="#0049ad", fg="white", justify=CENTER)
social_informational_frame_text = Label(social_informational_frame, text='"Social Life"\nThy Fame & Reputation.',
                                        font=("Small fonts", 20, 'bold'), bg="#f09c1f", fg="white", justify=CENTER)

health_informational_frame_text.pack()
mood_informational_frame_text.pack()
money_informational_frame_text.pack()
study_informational_frame_text.pack()
social_informational_frame_text.pack()


next_event_button = Button(game, text="SEND", command=processing_input, font=("Small fonts",20), justify=CENTER,
                           bg='gray', disabledforeground='black')

minititle_frame = Frame(game,bg="black")

black_frame = Frame(game,bg="black")

name_frame = Frame(game,bg='gray', highlightbackground='gray', highlightthickness=5)

event_name = Label(name_frame, text=f"{title}", font=("Small fonts", 40), bg='gray', fg="black", justify=CENTER)
event_name.pack()

event_dialogue.config(yscrollcommand=event_dialogue_scrollbar.set)
event_dialogue.bindtags((event_dialogue, game, 'all'))

miniEskolar = Image.open('Elements/Graphics/minititle.png')
miniEskolar_resized = miniEskolar.resize((400, 50))
minititle_image = ImageTk.PhotoImage(miniEskolar_resized)
minititle = Label(minititle_frame, image=minititle_image, bg='black')


giveup_button = Button(game, text="GIVE UP", command=giveup, font=("Small fonts",20), justify=CENTER, bg='red',
                       disabledforeground='black')

giveup_button2 = Button(game, text="REALLY?", command=giveup2, font=("Small fonts",20), justify=CENTER, bg='red')

giveup_button3 = Button(game, text="ARE YOU SURE?", command=giveup3, font=("Small fonts",20), justify=CENTER, bg='red')

giveup_button4 = Button(game, text="YOU'LL REGRET THIS!", command=giveup4, font=("Small fonts",20), justify=CENTER,
                        bg='red')

giveup_button5 = Button(game, text="OKAY THEN...", command=giveup5, font=("Small fonts",20), justify=CENTER, bg='red',
                        disabledforeground='black')

frame_of_a_failure = Frame(game,bg="black", height=0)
loading = Label(frame_of_a_failure, text='Loading...', font=("Small fonts", 30, 'bold'), bg="black", fg="red",
                justify=CENTER)


#COPYRIGHT: "We will be the only Tatlong Nagiisang Komsai"
copyright_frame = Frame(game,width=960, height=26, bg="black")
copyright_frame.place(relx = 0.5, y=720, anchor=S)
copyright_text = Label(game, text="E-SKOLAR NG BAYAN V1.00 (C) ANG NAGIISANG TATLONG KOMSAI 2023",
                       font=("Small fonts", 12, 'bold'), bg='black', fg="gray", justify=CENTER)
copyright_text.place(relx = 0.5, y=720, anchor=S)

game.mainloop()
