import pygame

class Cursor():
	def __init__(self):
		#initialises the controller and chooses the first contoller if multiple are connected to the device
		pygame.joystick.init()
		self.joystick = pygame.joystick.Joystick(0)
		self.joystick.init()

		#setting up all the buttons on the joystick
		self.a_button_pressed = False
		self.r1_button_pressed = False
		self.r2_button_pressed = False
		self.options_button_pressed = False

		#sets the starting position of the cursor
		self.cursor_x = 200
		self.cursor_y = 200
		
		#holds the current cursor motion values
		self.cursor_motion = [0,0]

		#creates a deadzone where no controller input will be recognised
		self.cursor_deadzone = 0.2
		#sets the cursor speed
		self.cursor_speed = 10
		#sets cursor colour
		self.cursor_colour = (0,255,0)
		#sets cursor size (raidus of circle)
		self.cursor_size = 50

	def controller_input(self):
		for event in pygame.event.get():
			if event.type == pygame.JOYAXISMOTION:
				#x axis
				if self.joystick.get_axis(0) != 0:
					self.cursor_motion[event.axis] = event.value
				#y axis
			if self.joystick.get_axis(1) != 0:
				self.cursor_motion[event.axis] = event.value
				if event.type == pygame.JOYBUTTONDOWN:
					if event.button == 0:
						self.a_button_pressed = True
					if event.button == 9:
						self.l1_button_pressed = True
					if event.button == 10:
						self.r1_button_pressed = True
					if event.button == 6:
						self.options_button_pressed = True

	def move_cursor(self):
		#x axis
		if abs(self.cursor_motion[0]) < self.deadzone:
			self.cursor_motion[0] = 0
		#y axis
		if abs(self.cursor_motion[1]) < self.deadzone:
			self.cursor_motion[1] = 0
	
		#moves the x and y position of the cursor
		self.cursor_x += self.cursor_motion[0] * self.cursor_speed
		self.cursor_y += self.cursor_motion[1] * self.cursor_speed

	def update_cursor(self,screen):
		pygame.draw.circle(screen,self.cursor_colour,(int(self.cursor_x),int(self.cursor_y)),self.cursor_size)

#JOYSTICK BUTTONS FOR SWITCH PRO CONTROLLER

#Left -> Right   - Axis 0
#Up -> Down      - Axis 1
#Left -> Right   - Axis 2
#Up -> Down      - Axis 3
#Out -> In       - Axis 4
#Out -> In       - Axis 5
#A Button        - Button 0
#B Button        - Button 1
#X Button        - Button 2
#Y Button        - Button 3
#- Button        - Button 4
#Home Button     - Button 5
#+ Button        - Button 6
#L. Stick In     - Button 7
#R. Stick In     - Button 8
#Left Bumper     - Button 9
#Right Bumper    - Button 10
#D-pad Up        - Button 11
#D-pad Down      - Button 12
#D-pad Left      - Button 13
#D-pad Right     - Button 14
#Capture Button  - Button 15