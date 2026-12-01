class Menus:
	def __init__(self,screen,*buttons):
		self.screen = screen
		self.buttons = buttons

	def update_menu(self,cursor):
		for button in self.buttons:
			button.button_update(cursor)
	
	def draw_menu(self):
		for button in self.buttons:
			button.draw_button(self.screen)
