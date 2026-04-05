import pygame
pygame.init()
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("My First Game Screen")
background_color = (255, 255, 255)
rect_color = (0, 255, 255)
text_color = (0,0,0)
rect_width, rect_height = 200, 100
rect_x = (640 - rect_width) // 2
rect_y = (480 - rect_height) // 2
rectangle = pygame.Rect(rect_x, rect_y, rect_width, rect_height)
font = pygame.font.SysFont(None, 40)
text = font.render("qwertyuiopasdfghjklzxcvbnm", True, text_color)
text_rect = text.get_rect(center=(320, 50))
running = True
while running:
    screen.fill(background_color)
    pygame.draw.rect(screen, rect_color, rectangle)
    screen.blit(text, text_rect)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.update()
