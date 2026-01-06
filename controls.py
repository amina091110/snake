import pygame,sys
from bullet import Bullet
from ino import Ino
import time

def events(screen, gun, bullet):
    """оброботка событий"""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            # right
            if event.key == pygame.K_d:
                gun.mright = True
            elif event.key == pygame.K_a:
                gun.mleft = True
            elif event.key == pygame.K_SPACE:
                new_bullet = Bullet(screen, gun)
                bullet.add(new_bullet)
        elif event.type == pygame.KEYUP:
            # right
            if event.key == pygame.K_d:
                gun.mright = False
            elif event.key == pygame.K_a:
                gun.mleft = False


def update(bg_color, screen, gun, inos, bullet):
    """обновления экрана"""
    screen.fill(bg_color)
    for bullet in bullet.sprites():
        bullet.draw_bullet()
    gun.output()
    inos.draw(screen)
    pygame.display.flip()

def update_bullets(inos, bullets):
    """обновлять позиции пуль"""
    bullets.update()
    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)
    collisions = pygame.sprite.groupcollide(bullets, inos, True, True)

def gun_kill(stats, screen, gun, inos, bullets):
    stats.guns_left -= 1
    inos.empty()
    bullets.empty()
    create_arwy(screen, inos)
    gun.create_gun()
    time.sleep(3)

def update_inos(stats, screen, gun, inos, bullets):
    inos.update()
    if pygame.sprite.spritecollideany(gun, inos):
        gun_kill(stats, screen, gun, inos, bullets)

def create_arwy(screen, inos):
    ino = Ino(screen)
    ino_width = ino.rect.width
    number_ino_x = int((550 - 2 * ino_width) / ino_width)
    ino_height = ino.rect.height
    number_ino_y = int((650 - 100 - 2 * ino_height) / ino_height)

    for row_number in range(number_ino_y):
        for ino_number in range(number_ino_x):
            ino = Ino(screen)
            ino.x = ino_width + (ino_width * ino_number)
            ino.y = ino_height + (ino_height * row_number)
            ino.rect.x = ino.x
            ino.rect.y = ino.rect.height + (ino.rect.height * row_number)
            inos.add(ino)
