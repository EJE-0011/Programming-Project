class Menus:
	def __init__(self,screen,*buttons):
		self.screen = screen
		self.buttons = buttons

	#checks if the buttons are being hovered over by the cursor
	def update_menu(self,cursor):
		for button in self.buttons:
			button.button_update(cursor)

	#draws all the buttons to the screen
	def draw_menu(self):
		for button in self.buttons:
			button.draw_button(self.screen)
