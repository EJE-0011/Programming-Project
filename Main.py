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
FPS = 30

def do_nothing():
	print("do nothing button pressed")
	pass

def load_main_menu():
	global current_menu
	current_menu = main_menu

def play():
	print("play button pressed")

def load_settings_menu():
	global current_menu
	current_menu = settings_menu

def quit_game():
	global running
	running = False

#1 pixel of a sprite is equivalent to 10 pixels on screen
play_button_sprite = pygame.image.load("Images/PlayButton.png")
play_button_highlighted_sprite = pygame.image.load("Images/PlayButtonHighlighted.png")
play_button_sprite = pygame.transform.scale(play_button_sprite, (310, 110))
play_button_highlighted_sprite = pygame.transform.scale(play_button_highlighted_sprite, (310, 110))

settings_button_sprite = pygame.image.load("Images/SettingsButton.png")
settings_button_highlighted_sprite = pygame.image.load("Images/SettingsButtonHighlighted.png")
settings_button_sprite = pygame.transform.scale(settings_button_sprite, (590, 110))
settings_button_highlighted_sprite = pygame.transform.scale(settings_button_highlighted_sprite, (590, 110))

quit_button_sprite = pygame.image.load("Images/QuitButton.png")
quit_button_highlighted_sprite = pygame.image.load("Images/QuitButtonHighlighted.png")
quit_button_sprite = pygame.transform.scale(quit_button_sprite, (310, 110))
quit_button_highlighted_sprite = pygame.transform.scale(quit_button_highlighted_sprite, (310, 110))

back_button_sprite = pygame.image.load("Images/BackButton.png")
back_button_highlighted_sprite = pygame.image.load("Images/BackButtonHighlighted.png")
back_button_sprite = pygame.transform.scale(back_button_sprite, (170, 150))
back_button_highlighted_sprite = pygame.transform.scale(back_button_highlighted_sprite, (170, 150))

#need to find a different way of doing this as the title image and settings image is not a button and does not need to be highlighted
title_image_sprite = pygame.image.load("Images/TitleImage.png")
title_image_sprite = pygame.transform.scale(title_image_sprite, (670, 260))

settings_image_sprite = pygame.image.load("Images/SettingsImage.png")
settings_image_sprite = pygame.transform.scale(settings_image_sprite, (650, 150))

#repeat for all buttons

play_button = Button(565,350,play_button_sprite,play_button_highlighted_sprite,play)
settings_button = Button(425,470,settings_button_sprite,settings_button_highlighted_sprite,load_settings_menu)
quit_button = Button(565,590,quit_button_sprite,quit_button_highlighted_sprite,quit_game)
back_button = Button(20,20,back_button_sprite,back_button_highlighted_sprite,load_main_menu)
title_image = Button(385,20,title_image_sprite,title_image_sprite,do_nothing)
settings_image = Button(395,20,settings_image_sprite,settings_image_sprite,do_nothing)
#repeat for all buttons

#defining all the menus
main_menu = Menus(screen,play_button,settings_button,quit_button,title_image)
settings_menu = Menus(screen,settings_image,back_button)

#repeat for all menus

#this will change depending on what menu needs to be loaded
current_menu = main_menu

cursor = Cursor()

#continuous game loop
running = True
#main game loop
while running:

	for event in pygame.event.get():
		#controller input
		if event.type == pygame.JOYAXISMOTION:
			cursor.controller_input(event)
		elif event.type == pygame.JOYBUTTONDOWN:
			cursor.controller_input(event)
		elif event.type == pygame.JOYBUTTONUP:
			cursor.controller_input(event)
		#quitting the game
		elif event.type == pygame.KEYDOWN:
			if event.key == pygame.K_ESCAPE:
				running = False
		elif event.type == pygame.QUIT:
			#print(event)
			running = False
		
	current_menu.update_menu(cursor)
	current_menu.draw_menu()
	cursor.move_cursor(screen)
	
	pygame.display.flip()
	Clock.tick(FPS)
	screen.fill((0,0,0))

pygame.quit()