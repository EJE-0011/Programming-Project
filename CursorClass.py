import pygame

class Cursor():
	def __init__(self):
		#initialises the controller and chooses the first contoller if multiple are connected to the device
		pygame.joystick.init()
		self.joystick = pygame.joystick.Joystick(0)
		#setting up all the buttons on the joystick
		self.a_button_pressed = False
		self.r1_button_pressed = False
		self.r2_button_pressed = False
		self.options_button_pressed = False
		self.menu_button_pressed = False

		#sets the starting position of the cursor
		self.cursor_x = 200
		self.cursor_y = 200
		
		#holds the current cursor motion values
		self.cursor_motion = [0,0]

		#creates a deadzone where no controller input will be recognised
		self.cursor_deadzone = 0.3
		#sets the cursor speed
		self.cursor_speed = 20
		#sets cursor colour
		self.cursor_colour = (255,255,255)
		#sets cursor size (radius of circle)
		self.cursor_size = 20
		#defines the maximum and minimum values for the cursor position, ensuring it doesn't go off screen
		self.max_x = 1440
		self.min_x = 0
		self.max_y = 810
		self.min_y = 0

	#handles all the controller input
	def controller_input(self,event):
		#detects if the joystick has moved and updates it
		if event.type == pygame.JOYAXISMOTION:
			self.cursor_motion[0] = self.joystick.get_axis(0)
			self.cursor_motion[1] = self.joystick.get_axis(1)

		#detects if a button has been pressed
		elif event.type == pygame.JOYBUTTONDOWN:
			if event.button == 0:
				self.a_button_pressed = True
			if event.button == 9:
				self.l1_button_pressed = True
			if event.button == 10:
				self.r1_button_pressed = True
			if event.button == 6:
				self.options_button_pressed = True
			if event.button == 7:
				self.menu_button_pressed = True

		#detects if a button has been released
		elif event.type == pygame.JOYBUTTONUP:
			if event.button == 0:
				self.a_button_pressed = False
			if event.button == 9:
				self.l1_button_pressed = False
			if event.button == 10:
				self.r1_button_pressed = False
			if event.button == 6:
				self.options_button_pressed = False
			if event.button == 7:
				self.menu_button_pressed = False

	#applies the deadzone and moves the cursor
	def move_cursor(self,screen):
		#x axis
		if abs(self.cursor_motion[0]) < self.cursor_deadzone:
			self.cursor_motion[0] = 0
		#y axis
		if abs(self.cursor_motion[1]) < self.cursor_deadzone:
			self.cursor_motion[1] = 0
	
		#moves the x and y position of the cursor
		self.cursor_x += self.cursor_motion[0] * self.cursor_speed
		self.cursor_y += self.cursor_motion[1] * self.cursor_speed

		#ensures the cursor stays within the screen boundaries
		self.cursor_x = max(self.min_x, min(self.max_x, self.cursor_x))
		self.cursor_y = max(self.min_y, min(self.max_y, self.cursor_y))

		pygame.draw.circle(screen,(255,255,255),(int(self.cursor_x),int(self.cursor_y)),(self.cursor_size+5))
		pygame.draw.circle(screen,self.cursor_colour,(int(self.cursor_x),int(self.cursor_y)),self.cursor_size)

#JOYSTICK BUTTONS FOR SWITCH PRO CONTROLLER

#Horizontal Axis - Axis 0
#Vertical Axis   - Axis 1

#A               - Button 0
#B               - Button 1
#X               - Button 2
#Y               - Button 3
#-               - Button 4
#Home            - Button 5
#+               - Button 6
#L3              - Button 7
#R3              - Button 8
#L1              - Button 9
#R1              - Button 10
#Up D-pad        - Button 11
#Down D-pad      - Button 12
#Left D-pad      - Button 13
#Right D-pad     - Button 14
#Screenshot      - Button 15