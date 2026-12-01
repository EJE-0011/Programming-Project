import pygame, os, math
from ButtonClass import *
from MenuClass import *
from CursorClass import *
pygame.init()

#chooses monitor one as the monitor to display the window on
os.environ['SDL_VIDEO_CENTERED'] = "1"

#sets the screen width and height
screen_width = 1440
screen_height = 810

#creates the screen the game will run on
screen = pygame.display.set_mode((screen_width, screen_height))

#initialises the clock which will be used to set an FPS for the game
Clock = pygame.time.Clock()

def load_main_menu():
	current_menu = main_menu

def play():
	print("hi")

def load_settings_menu():
	#current_menu = settings_menu
	print("hi")

def quit_game():
	pygame.quit()

play_button_sprite = pygame.image.load("Images/PlayButton.png")
play_button_highlighted_sprite = pygame.image.load("Images//PlayButton.png") #needs changing
settings_button_sprite = pygame.image.load("Images/SettingsButton.png")
settings_button_highlighted_sprite = pygame.image.load("Images/SettingsButton.png") #needs changing
quit_button_sprite = pygame.image.load("Images/QuitButton.png")
quit_button_highlighted_sprite = pygame.image.load("Images/QuitButton.png") #needs changing

#repeat for all buttons

play_button = Button(200,200,play_button_sprite,play_button_highlighted_sprite,play)
settings_button = Button(200,400,settings_button_sprite,settings_button_highlighted_sprite,load_settings_menu)
quit_button = Button(200,600,quit_button_sprite,quit_button_highlighted_sprite,quit_game)
#repeat for all buttons

#defining all the menus
main_menu = Menus(screen,play_button,settings_button,quit_button)
#repeat for all menus

#this will change depending on what menu needs to be loaded
current_menu = main_menu

cursor = Cursor()

#continuous game loop
running = True

#main game loop
while running:

	#needed for closing the game
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False

	cursor.controller_input()
	cursor.move_cursor()
	current_menu.update_menu(cursor)
	current_menu.draw_menu()
	cursor.update_cursor()
	pygame.display.flip

	pygame.display.flip
	Clock.tick(30)
