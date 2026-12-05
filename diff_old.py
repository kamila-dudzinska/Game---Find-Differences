"""
Created on Sunday 18.07.2026
Extended on Tuesday 14.10.2026
Extended on Saturday 21.11.2026

@author: Kamila Dudzińska

This file initializes the game window, loads image, and manages user interaction.
It serves as the entry point for the project and can be run directly by .exe. file.

Libraries:
threading - lib. to achieve concurency by running miltiple threads simultaneously.
pygema - open source lib. designed for multimedia app and teo-dimensial games.
Tkinter - buil-in GUI toolkit. To create desktop app with windows, menu, buttons.

"""

# functions & preparations
# built-in (standard)
import os
import sys
import threading
import queue
import tkinter as tk
import tkinter.font as tkfont

# third-party modules
import pygame
from pygame import Rect

# background:
# PyInstaller unpacks resources to when running from .exe
katalog = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))

# size
WIDTH = 940
HEIGHT = 630

# click tolerance around each difference, in pixels
MARGINES = 10
def trafiony(region, pos):
    return region.inflate(2 * MARGINES, 2 * MARGINES).collidepoint(pos)

# area of differences level 1 
# I used Rect to define the area
region11 = Rect((60, 250), (50,50))
region12 = Rect((500, 250), (50,50))

region21 = Rect((80,400), (50,50))
region22 = Rect((520,400), (50,50))

region31 = Rect((250,460), (60,50))
region32 = Rect((680,460), (60,50))

# area of differences - level 2: 
offset_2 = 442
size_rect_2 = 40
 
def para(x, y, offset=offset_2):
    # square area centered on (x, y) on the left picture + the same area on the right picture
    left = Rect((x - size_rect_2 // 2, y - size_rect_2 // 2), (size_rect_2, size_rect_2))
    return left, left.move(offset, 0)
 
# levels: image + list of pairs (left area, right area)
POZIOMY = [
    {"obrazek": "dif.png", "icon": "amulet.png", "icon_name": "Green amulet",
     "description": ["Two Nigerian women in vivid yellow and green traditional dresses.",
                     "They wear large golden earrings and long beaded necklaces.",
                     "Their heads are wrapped in 'Gele', a festive headwrap for weddings."],
     "regiony": [(region11, region12),          #earrings
                 (region21, region22),          #"infinity sign"
                 (region31, region32)]},        # necklace
    {"obrazek": "china.jpg", "icon": "medalion.png", "icon_name": "Medallion",
     "description": ["Two Chinese women in red and teal Hanfu robes embroidered with gold.",
                     "Their hair is styled in high buns with golden pins and jade ornaments.",
                     "Behind them you can see a traditional pavilion and a stone garden."],
     "regiony": [para(197, 220),    # jewelley forehead
                 para(152, 252),    # mole
                 para(380, 144),    # golden jewellery
                 para(422, 237),    # eearrings
                 para(377, 401),    # "100"
                 para(419, 450),    # sleeve
                 para(279, 506),    # skirt
                 para(73, 538)]},   # circle corner
    # level 3:
    {"obrazek": "paraguay_940.png", "icon": "skarabeusz.png", "icon_name": "Scarab",
     "description": ["Two Paraguayan women in white embroidered lace dresses.",
                     "They wear golden earrings and layered golden necklaces.",
                     "Behind them you can see a wooden veranda and a river valley."],
     "regiony": [para(357, 240, 467),   # emerald
                 para(406, 231, 467),   # pink tree
                 para(139, 430, 467),   # mole on wrist
                 para(100, 498, 467),   # purple tick
                 para(51, 523, 467)]},  # pink heart 
]
 
# the path to file was hidden due to safety reasons.
backgrounds = [pygame.image.load(os.path.join(katalog, 'images', p["obrazek"])) for p in POZIOMY]
 
# current level
poziom = 0
regiony = POZIOMY[poziom]["regiony"]
background = backgrounds[poziom]
 
# list of points
lista = [False] * len(regiony)

# close game
zdarzenia = queue.Queue() 
new_window = threading.Event()

def show_ending(gamer_result, num_differences, is_next, icon, icon_name):

    def window_tk():
        window = tk.Tk()
        window.title("Game over!")

        # the same size as the game window (WIDTH x HEIGHT), can't be resized
        wid = WIDTH
        hh = HEIGHT
        screen_el = f"{wid}x{hh}+{int(window.winfo_screenwidth()/2 - wid/2)}+{int(window.winfo_screenheight()/2 - hh/2)}"
        window.geometry(screen_el)
        window.resizable(False, False)
        window.configure(bg="#2C3E50")
        font_header = tkfont.Font(root=window, 
                                  family="Helvetica", 
                                  size=22, 
                                  weight="bold")
        fontt = tkfont.Font(root=window, family="Helvetica", size=14)
        font_button = tkfont.Font(root=window, 
                                  family="Helvetica", 
                                  size=14, 
                                  weight="bold")

        label_header = tk.Label(window,
                                text="WOW! You win!",
                                fg="#1ABC9C",           #dim light green
                                bg="#2C3E50",           #dim dark grey
                                font=font_header)
        label_header.pack(pady=(120, 10))      # 120 - content in the middle of the big window

        text_result = f"Found {gamer_result}/{num_differences} elements!"
        label_result = tk.Label(window,
                               text=text_result,
                               fg="#ECF0F1",            #light grayish
                               bg="#2C3E50",            #dim dark grey
                               font=fontt)
        label_result.pack(pady=10)

        # the artifact won on this level
        # master=window - the image must belong to this window's Tk (this runs in a separate thread)
        icon_img = tk.PhotoImage(master=window, file=os.path.join(katalog, 'images', 'rewards', icon))
        label_icon = tk.Label(window,
                              image=icon_img,
                              bg="#2C3E50")
        label_icon.image = icon_img                 # keep a reference, otherwise the image disappears
        label_icon.pack()

        label_reward = tk.Label(window,
                                text=f"Your reward: {icon_name}",
                                fg="#1ABC9C",           #dim light green
                                bg="#2C3E50",           #dim dark grey
                                font=fontt)
        label_reward.pack(pady=(5, 0))

        frame = tk.Frame(window, 
                         bg="#2C3E50")          #dim dark grey
        frame.pack(pady=20)

        
        def play_again():
            zdarzenia.put('next' if is_next else 'final')
            window.destroy()

        
        def exit_game():
            zdarzenia.put('exit')
            window.destroy()
            
        # closing with X works like Exit
        window.protocol("WM_DELETE_WINDOW", exit_game)

        
        btn_restart = tk.Button(
            frame,
            text="Next level" if is_next else "Finish",
            command=play_again,
            bg="#2ECC71",                   #lime green
            fg="#ECF0F1",                   #light grayish
            font=font_button,
            activebackground="#27AE60",     #dark lime green
            activeforeground="white",
            bd=0, padx=15, pady=8
        )
        
        btn_restart.pack(side=tk.LEFT, padx=10)

        btn_wyjscie = tk.Button(
            frame,
            text="Exit",
            command=exit_game,
            bg="#E74C3C",                   #bright red
            fg="#ECF0F1",
            font=font_button,
            activebackground="#C0392B",     #strong red
            activeforeground="#ECF0F1",     #light grayish
            bd=0, padx=15, pady=8
        )
        btn_wyjscie.pack(side=tk.LEFT, padx=10)

        window.mainloop()

    new_window.set()
    thread = threading.Thread(target=window_tk)
    thread.daemon = True
    thread.start()
    
def intro():
    window = tk.Tk()
    window.title("Find the differences – intro")

    # not resizable
    wid = WIDTH
    hh = HEIGHT
    screen_el = f"{wid}x{hh}+{int(window.winfo_screenwidth() / 2 - wid / 2)}+{int(window.winfo_screenheight() / 2 - hh / 2)}"
    window.geometry(screen_el)
    window.resizable(False, False)
    window.configure(bg="#2C3E50")

    font_header = tkfont.Font(root=window, 
                              family="Helvetica", 
                              size=18, 
                              weight="bold")
    fontt = tkfont.Font(root=window, 
                        family="Helvetica", 
                        size=12)
    font_button = tkfont.Font(root=window, 
                              family="Helvetica", 
                              size=14, 
                              weight="bold")

    # 'start_old' picture on the left part of the window (a Canvas can show a picture and draw on it)
    canvas = tk.Canvas(window, 
                       width=wid, 
                       height=hh, 
                       bg="#2B1D14",            #dark brown
                       highlightthickness=0)   
    canvas.pack()
    start_img = tk.PhotoImage(master=window, 
                              file=os.path.join(katalog, 'images', 'start_old_left.png'))
    canvas.create_image(0, 0, 
                        image=start_img, 
                        anchor="nw")
    canvas.image = start_img                    # zatrzymuje obrazke

    # prawo - zasady gry
    description = (
        "Your task:\n"
        "- Look carefully at both images\n"
        "- Find all possible differences in the picture\n"
        "- Click on the spots where the images differ - right picture\n\n"
        "Before each level you will see a short description of the picture."
    )

    canvas.create_rectangle(590, 16, 924, 614, 
                            fill="#F3E5C4",         #cream
                            outline="#C9A227",      #gold frame
                            width=3)  
    canvas.create_rectangle(597, 23, 917, 607, outline="#C9A227", width=1)                    
    canvas.create_text(757, 70, 
                       text="Find the differences!", 
                       fill="#4A3222",              #dark brown
                       font=font_header)  
    canvas.create_line(640, 102, 874, 102, 
                       fill="#C9A227", 
                       width=2)                           
    canvas.create_text(757, 130, 
                       text=description, 
                       fill="#4A3222",              #gold line
                       font=fontt,
                       justify="left", 
                       width=280, 
                       anchor="n")

    # the 3 artifacts to collect:
    canvas.create_text(757, 360, 
                       text="Collect all 3 artifacts:", 
                       fill="#4A3222", font=fontt)
    canvas.icons = []                           
    for n, file in enumerate(["amulet.png", "medalion.png", "skarabeusz.png"]):
        icon_img = tk.PhotoImage(master=window, 
                                 file=os.path.join(katalog, 'images', 'rewards', file)).subsample(2)
        canvas.create_image(667 + n * 90, 425, image=icon_img)
        canvas.icons.append(icon_img)

    # Play button
    def start_game():
        window.quit()


    # wide button squoval
    btn_w = 168                                # szerokość w pixelach 280 - 20% z każdej strony
    btn_h = 60                                 # wysokość w pixelach
    r = 26                                     # zaokrąglenie rogów
    btn_start = canvas                         # button
    canvas.config(cursor="hand2")
    points = [r, 0, r, 0, btn_w - r, 0, btn_w - r, 0, btn_w, 0,
              btn_w, r, btn_w, r, btn_w, btn_h - r, btn_w, btn_h - r, btn_w, btn_h,
              btn_w - r, btn_h, btn_w - r, btn_h, r, btn_h, r, btn_h, 0, btn_h,
              0, btn_h - r, 0, btn_h - r, 0, r, 0, r, 0, 0]
    shape = btn_start.create_polygon(points, 
                                     smooth=True,       #brown
                                     fill="#6B4423", 
                                     tags="play")   
    btn_start.create_text(btn_w // 2, btn_h // 2, text="Play",
                          fill="#F3E5C4",               #cream
                          font=font_button, 
                          tags="play")               
    btn_start.move("play", 757 - btn_w // 2, 520)   

    # hover and click
    btn_start.tag_bind("play", "<Enter>", lambda event: btn_start.itemconfig(shape, 
                                                                             fill="#8A5A2B"))  
    btn_start.tag_bind("play", "<Leave>", lambda event: btn_start.itemconfig(shape, 
                                                                             fill="#6B4423"))
    btn_start.tag_bind("play", "<Button-1>", lambda event: start_game())

    window.protocol("WM_DELETE_WINDOW", start_game)
    window.mainloop()
    
    # position of window
    position = f"{window.winfo_rootx()},{window.winfo_rooty()}"
    window.destroy()
    return position


# Background music
try:
    pygame.mixer.init()
    pygame.mixer.music.load(os.path.join(katalog, 'music', 'travel.mp3'))
    pygame.mixer.music.set_volume(0.3)      # 0.0 - silence, 1.0 - full volume
    pygame.mixer.music.play(-1)             # -1 = repeat forever - loop
except pygame.error:
    print("No music")

#= Intro:
position = intro()


# MAIN GAME LOOP — PURE PYGAME
os.environ['SDL_VIDEO_WINDOW_POS'] = position     # game window exactly where the intro was
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Find the differences")
clock = pygame.time.Clock()
pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_CROSSHAIR)
font_hud = pygame.font.SysFont("Helvetica", 
                               24, 
                               bold=True)
font_desc = pygame.font.SysFont("Helvetica", 24)
time_start = pygame.time.get_ticks()
time = 0
show_description = True     

# final picture after the last level, with "Congratulations!" and two buttons
final_img = pygame.image.load(os.path.join(katalog, 'images', 'end_old_940.png'))
font_final = pygame.font.SysFont("Helvetica", 29, bold=True)
final_screen = False
btn_again = Rect((WIDTH // 2 - 170, HEIGHT - 90), (150, 50))
btn_exit = Rect((WIDTH // 2 + 20, HEIGHT - 90), (150, 50))

running = True

while running:
    while not zdarzenia.empty():
        action = zdarzenia.get()
        new_window.clear()
        if action == "next":
            poziom += 1
        elif action == "restart":
            poziom = 0
            final_screen = False
        elif action == "final":
            final_screen = True
            final_start = pygame.time.get_ticks()
        if action in ("next", "restart"):
            regiony = POZIOMY[poziom]["regiony"]
            background = backgrounds[poziom]
            lista = [False] * len(regiony)
            time_start = pygame.time.get_ticks()
            time = 0
            show_description = True
        if action == "exit":
            running = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # buttons Play again & Exit
        if event.type == pygame.MOUSEBUTTONDOWN and final_screen:
            if btn_again.collidepoint(event.pos):
                zdarzenia.put('restart')
            elif btn_exit.collidepoint(event.pos):
                zdarzenia.put('exit')
            continue

        # mouse click - start game
        if event.type == pygame.MOUSEBUTTONDOWN and show_description:
            show_description = False
            time_start = pygame.time.get_ticks()     # time counts from now
            continue

        # mouse click
        if event.type == pygame.MOUSEBUTTONDOWN and not new_window.is_set():
            pos = event.pos     
            for i, (left, right) in enumerate(regiony):
                if trafiony(left, pos) or trafiony(right, pos):
                    print(f"{i + 1} Element found!")
                    lista[i] = True

            if all(lista):
                print("You win!")
                show_ending(sum(lista), len(lista), poziom + 1 < len(POZIOMY),
                            POZIOMY[poziom]["icon"], POZIOMY[poziom]["icon_name"])
                

    # draw background
    screen.fill((44, 62, 80))       # paraguay.png is smaller than the window
    screen.blit(background, (0,0))

    # draw found regions - red rectangle 
    for i, (left, right) in enumerate(regiony):
        if lista[i]:
            pygame.draw.rect(screen, (255,0,0), left, 3)
            pygame.draw.rect(screen, (255,0,0), right, 3)

    if not all(lista) and not show_description:
        time = (pygame.time.get_ticks() - time_start) // 1000
    text = f"Level {poziom + 1}   Found: {sum(lista)}/{len(lista)}   Time: {time}s"
    sign = font_hud.render(text, True, (255, 255, 255))
    tlo = sign.get_rect(topleft=(10, 10)).inflate(12, 6)
    pygame.draw.rect(screen, (0, 0, 0), tlo)
    screen.blit(sign, (10, 10))

    # picture description before the level
    if show_description:
        cover = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        cover.fill((44, 62, 80, 235))               #dim dark grey, like the Tk windows
        screen.blit(cover, (0, 0))
        lines = [f"Level {poziom + 1}", ""] + POZIOMY[poziom]["description"] + ["", "Click to start"]
        for n, line in enumerate(lines):
            line_sign = font_desc.render(line, True, (236, 240, 241))     #light grayish
            screen.blit(line_sign, line_sign.get_rect(center=(WIDTH // 2, 190 + n * 40)))

    # final picture
    if final_screen:
        screen.blit(final_img, (0, 0))
        if pygame.time.get_ticks() - final_start > 2000:
            sign = font_final.render("Congratulations!", True, "#FFD45A")         # gold letters
            sign.set_alpha(128)                                                    # 50% transparent
            rect = sign.get_rect(center=(WIDTH // 2, 110))
            screen.blit(sign, rect)
            # shine: a light gold stripe moving across the letters
            shine = font_final.render("Congratulations!", True, "#FFF6C8")
            shine.set_alpha(128)
            x = (pygame.time.get_ticks() // 6) % (rect.width + 150) - 75
            if 0 <= x < rect.width:
                screen.blit(shine, (rect.x + x, rect.y), area=pygame.Rect(x, 0, 16, rect.height))
        for btn, color, label in [(btn_again, "#2ECC71", "Play again"), (btn_exit, "#E74C3C", "Exit")]:
            pygame.draw.rect(screen, color, btn, border_radius=20)
            label_sign = font_hud.render(label, True, (236, 240, 241))
            screen.blit(label_sign, label_sign.get_rect(center=btn.center))

    pygame.display.flip()
    clock.tick(60)

if pygame.mixer.get_init():
    pygame.mixer.music.stop()               # music stops
pygame.quit()

