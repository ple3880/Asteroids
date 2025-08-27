import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    updatable_group = pygame.sprite.Group()
    drawable_group = pygame.sprite.Group()
    asteroids_group = pygame.sprite.Group()
    shot_group = pygame.sprite.Group()

    Player.containers = (updatable_group,drawable_group)
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    Asteroid.containers = (asteroids_group, updatable_group, drawable_group)
    AsteroidField.containers = updatable_group
    asteroid_field = AsteroidField()

    Shot.containers = (shot_group, updatable_group, drawable_group)


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        updatable_group.update(dt)
        for a in asteroids_group:
            if a.is_collision(player):
                print("Game over!")
                sys.exit()

            for shot in shot_group:
                if a.is_collision(shot):
                    shot.kill()
                    a.split()

            
            
        screen.fill("black")

        for i in drawable_group:
            i.draw(screen)
        
        pygame.display.flip()
        
        dt = clock.tick(60)/1000



if __name__ == "__main__":
    main()
