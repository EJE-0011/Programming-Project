class Button:
	def __init__(self,button_x_position,button_y_position,button_sprite,button_highlighted_sprite,button_action):
		#x position of the button
		self.a_position = button_x_position
		#y position of the button
		self.y_position = button_y_position
		self.action = button_action

		#loads the two different sprites of the button
		self.button_sprite = button_sprite
		self.button_highlighted_sprite = button_highlighted_sprite
		#sets the unhighlighted sprite as standard
		self.image = self.button_sprite
		self.button_highlighted = False

		#creates a rectangle the same dimensions as the image (used for collision detection with cursor)
		self.rect = self.image.get_rect(topleft=(button_x_position,button_y_position))

	#checks if the button is being hovered over and changes the sprite if it is
	#also checks if the button is being pressed and runs the action if it is
	def button_update(self,cursor):
		if self.rect.collidepoint(cursor.cursor_x,cursor.cursor_y):
			self.button_highlighted = True
			self.image = self.button_highlighted_sprite
		else:
			self.button_highlighted = False
			self.image = self.button_sprite
		if self.button_highlighted and cursor.a_button_pressed:
			self.action()

	#draws the button to the screen
	def draw_button(self,screen):
		screen.blit(self.image,self.rect)
