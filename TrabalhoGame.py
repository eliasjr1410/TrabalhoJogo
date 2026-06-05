import pygame

print("Setup Start")
pygame.init()
window = pygame.display.set_mode(size=(600, 480))

print("Loop Setup Start")
while True:
   for event in pygame.event.get():
       if event.type == pygame.QUIT: #Evento para fechar a janela
           pygame.quit()
           quit()

