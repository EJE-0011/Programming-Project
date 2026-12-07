import pygame

pygame.init()
pygame.joystick.init()

print("Controllers:", pygame.joystick.get_count())

for i in range(pygame.joystick.get_count()):
    controller = pygame.joystick.Joystick(i)
    controller.init()
    print(controller.get_name())