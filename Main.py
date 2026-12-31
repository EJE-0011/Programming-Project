import pygame, os, math
from ButtonClass import *
from MenuClass import *
from CursorClass import *
from LevelClass import *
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

gamestate_menu = 1
gamestate_level = 2
gamestate = gamestate_menu
#print(gamestate)

#defining the cursor
cursor = Cursor()

cursor_colours = ["#3973ad","#94241a","#317545","#edac4a","#b3508d","#d16630"]

#defining the array which will hold all of the walls in the level
walls = []

#defining all of the levels
#each square is made up of 90x90 pixels, meaning each level is 9 squares tall and 16 squares wide
levels = [[],
	[
	"WWWWWWWWWWWWWWWW",
	"W..............W",
	"W..............W",
	"W..............W",
	"W..............W",
	"W..............W",
	"W..............W",
	"W..............W",
	"WWWWWWWWWWWWWWWW"],
	[
	"WWWWWWWWWWWWWWWW",
	"W..............W",
	"W..............W",
	"W.......W......W",
	"W.......W......W",
	"W.......W......W",
	"W..............W",
	"W..............W",
	"WWWWWWWWWWWWWWWW"],
]

#placeholder function for anything that doesn't do anything yet
def do_nothing():
	print("do nothing button pressed")
	pass

#button functions
#loads the main menu
def load_main_menu():
	global current_menu
	current_menu = main_menu
#loads the level select menu
def play():
	global current_menu
	current_menu = level_select_menu
#loads the settings menu
def load_settings_menu():
	global current_menu
	current_menu = settings_menu
#quits the game
def quit_game():
	global running
	running = False
def set_level(level_number):
	global gamestate
	gamestate = gamestate_level
	global current_level_number
	current_level_number = level_number
	global current_level_data
	global levels
	current_level_data = Levels(levels[level_number],walls)
def set_cursor_colour(current_colour):
	cursor.cursor_colour = pygame.Color(current_colour)

#1 pixel of a sprite is equivalent to 10 pixels on screen
#buttons for navigating the menus
play_button_sprite = pygame.transform.scale(pygame.image.load("Images/PlayButton.png"), (310, 110))
play_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/PlayButtonHighlighted.png"), (310, 110))
settings_button_sprite = pygame.transform.scale(pygame.image.load("Images/SettingsButton.png"), (590, 110))
settings_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/SettingsButtonHighlighted.png"), (590, 110))
quit_button_sprite = pygame.transform.scale(pygame.image.load("Images/QuitButton.png"), (310, 110))
quit_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/QuitButtonHighlighted.png"), (310, 110))
back_button_sprite = pygame.transform.scale(pygame.image.load("Images/BackButton.png"), (120, 110))
back_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/BackButtonHighlighted.png"), (120, 110))

#colour options in the settings menu
blue_button_sprite = pygame.transform.scale(pygame.image.load("Images/BlueButton.png"), (120, 110))
blue_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/BlueButtonHighlighted.png"), (120, 110))
red_button_sprite = pygame.transform.scale(pygame.image.load("Images/RedButton.png"), (120, 110))
red_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/RedButtonHighlighted.png"), (120, 110))
green_button_sprite = pygame.transform.scale(pygame.image.load("Images/GreenButton.png"), (120, 110))
green_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/GreenButtonHighlighted.png"), (120, 110))
yellow_button_sprite = pygame.transform.scale(pygame.image.load("Images/YellowButton.png"), (120, 110))
yellow_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/YellowButtonHighlighted.png"), (120, 110))
pink_button_sprite = pygame.transform.scale(pygame.image.load("Images/PinkButton.png"), (120, 110))
pink_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/PinkButtonHighlighted.png"), (120, 110))
orange_button_sprite = pygame.transform.scale(pygame.image.load("Images/OrangeButton.png"), (120, 110))
orange_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/OrangeButtonHighlighted.png"), (120, 110))

#level number buttons in the level select menu
level_1_button_sprite = pygame.transform.scale(pygame.image.load("Images/LevelOneButton.png"), (120, 110))
level_1_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/LevelOneButtonHighlighted.png"), (120, 110))
level_2_button_sprite = pygame.transform.scale(pygame.image.load("Images/LevelTwoButton.png"), (120, 110))
level_2_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/LevelTwoButtonHighlighted.png"), (120, 110))
level_3_button_sprite = pygame.transform.scale(pygame.image.load("Images/LevelThreeButton.png"), (120, 110))
level_3_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/LevelThreeButtonHighlighted.png"), (120, 110))
level_4_button_sprite = pygame.transform.scale(pygame.image.load("Images/LevelFourButton.png"), (120, 110))
level_4_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/LevelFourButtonHighlighted.png"), (120, 110))
level_5_button_sprite = pygame.transform.scale(pygame.image.load("Images/LevelFiveButton.png"), (120, 110))
level_5_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/LevelFiveButtonHighlighted.png"), (120, 110))
level_6_button_sprite = pygame.transform.scale(pygame.image.load("Images/LevelSixButton.png"), (120, 110))
level_6_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/LevelSixButtonHighlighted.png"), (120, 110))
level_7_button_sprite = pygame.transform.scale(pygame.image.load("Images/LevelSevenButton.png"), (120, 110))
level_7_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/LevelSevenButtonHighlighted.png"), (120, 110))
level_8_button_sprite = pygame.transform.scale(pygame.image.load("Images/LevelEightButton.png"), (120, 110))
level_8_button_highlighted_sprite = pygame.transform.scale(pygame.image.load("Images/LevelEightButtonHighlighted.png"), (120, 110))

#need to find a different way of doing this as the title image and settings image is not a button and does not need to be highlighted
title_image_sprite = pygame.transform.scale(pygame.image.load("Images/TitleImage.png"), (670, 260))
settings_image_sprite = pygame.transform.scale(pygame.image.load("Images/SettingsImage.png"), (650, 150))
laser_colour_image_sprite = pygame.transform.scale(pygame.image.load("Images/LaserColourImage.png"), (830, 110))

#defining all the buttons for menu navigation
play_button = Button(565,350,play_button_sprite,play_button_highlighted_sprite,play)
settings_button = Button(425,470,settings_button_sprite,settings_button_highlighted_sprite,load_settings_menu)
quit_button = Button(565,590,quit_button_sprite,quit_button_highlighted_sprite,quit_game)
back_button = Button(20,20,back_button_sprite,back_button_highlighted_sprite,load_main_menu)

#defining all the level select buttons
level_1_button = Button(230,200,level_1_button_sprite,level_1_button_highlighted_sprite,lambda:set_level(1))
level_2_button = Button(400,200,level_2_button_sprite,level_2_button_highlighted_sprite,lambda:set_level(2))
level_3_button = Button(570,200,level_3_button_sprite,level_3_button_highlighted_sprite,do_nothing)
level_4_button = Button(740,200,level_4_button_sprite,level_4_button_highlighted_sprite,do_nothing)
level_5_button = Button(910,200,level_5_button_sprite,level_5_button_highlighted_sprite,do_nothing)
level_6_button = Button(1080,200,level_6_button_sprite,level_6_button_highlighted_sprite,do_nothing)
level_7_button = Button(230,330,level_7_button_sprite,level_7_button_highlighted_sprite,do_nothing)
level_8_button = Button(400,330,level_8_button_sprite,level_8_button_highlighted_sprite,do_nothing)
#defining all the images
title_image = Button(385,20,title_image_sprite,title_image_sprite,do_nothing)
settings_image = Button(395,20,settings_image_sprite,settings_image_sprite,do_nothing)
laser_colour_image = Button(190,200,laser_colour_image_sprite,laser_colour_image_sprite,do_nothing)
#defining all the colour option buttons
blue_button = Button(230,330,blue_button_sprite,blue_button_highlighted_sprite,lambda:set_cursor_colour(cursor_colours[0]))
red_button = Button(400,330,red_button_sprite,red_button_highlighted_sprite,lambda:set_cursor_colour(cursor_colours[1]))
green_button = Button(570,330,green_button_sprite,green_button_highlighted_sprite,lambda:set_cursor_colour(cursor_colours[2]))
yellow_button = Button(740,330,yellow_button_sprite,yellow_button_highlighted_sprite,lambda:set_cursor_colour(cursor_colours[3]))
pink_button = Button(910,330,pink_button_sprite,pink_button_highlighted_sprite,lambda:set_cursor_colour(cursor_colours[4]))
orange_button = Button(1080,330,orange_button_sprite,orange_button_highlighted_sprite,lambda:set_cursor_colour(cursor_colours[5]))

#defining all the menus
main_menu = Menus(screen,play_button,settings_button,quit_button,title_image)
settings_menu = Menus(screen,settings_image,laser_colour_image,back_button,red_button,blue_button,green_button,yellow_button,pink_button,orange_button)
level_select_menu = Menus(screen,level_1_button,level_2_button,level_3_button,level_4_button,level_5_button,level_6_button,level_7_button,level_8_button,back_button)

#this will change depending on what menu needs to be loaded
current_menu = main_menu

#defining the first level
level_1 = Levels(levels[0], walls)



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
			if event.button == 7:
				gamestate = gamestate_menu
		elif event.type == pygame.JOYBUTTONUP:
			cursor.controller_input(event)
		#quitting the game
		elif event.type == pygame.KEYDOWN:
			if event.key == pygame.K_ESCAPE:
				running = False
		elif event.type == pygame.QUIT:
			#print(event)
			running = False
	#print(gamestate)
	if gamestate == gamestate_menu:
		current_menu.update_menu(cursor)
		current_menu.draw_menu()
		cursor.move_cursor(screen)
	elif gamestate == gamestate_level:
		current_level_data.draw_level(screen)
		cursor.move_cursor(screen)
	
	pygame.display.flip()
	Clock.tick(FPS)
	screen.fill((0,0,0))

pygame.quit()