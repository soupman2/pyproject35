import pygame
import random

pygame.init()

screen = pygame.display.set_mode((1200, 700))
pygame.display.set_caption("crisp dvd screensaver")
clock = pygame.time.Clock()


class bounce(pygame.sprite.Sprite):
    def __init__(self, colour):
        super().__init__()
        self.image = pygame.Surface((120, 70))

        self.image.fill(colour)

        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]

        self.rect = self.image.get_rect(
            x=random.randint(0, 1200 - 120), y=random.randint(0, 700 - 70)
        )

    def update(self):
        self.rect.move_ip(self.velocity)
        if self.rect.left <= 0 or self.rect.right >= 1200:
            self.velocity[0] *= -1
        if self.rect.top <= 0 or self.rect.bottom >= 700:
            self.velocity[1] *= -1

sprt1 = bounce(pygame.Color("red"))
sprt2 = bounce(pygame.Color("yellow"))
sprt3 = bounce(pygame.Color("green"))
sprt4 = bounce(pygame.Color("blue"))

sprts = pygame.sprite.Group(sprt1, sprt4, sprt2, sprt3)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    sprts.update()
    screen.fill(pygame.Color("black"))
    sprts.draw(screen)
    pygame.display.flip()
    clock.tick(120)
