import sys

import pygame

import shot
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import PLAYER_SHOOT_SPEED, SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)
    aField = AsteroidField()
    print(f"Player.containers: {Player.containers}")
    new_player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    print(f"updatable: {list(updatable)}")
    print(f"drawable: {list(drawable)}")
    game_clock = pygame.time.Clock()
    while True:
        dt = (game_clock.tick(60)) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            for player_shot in shots:
                if asteroid.collides_with(player_shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    player_shot.kill()
            if asteroid.collides_with(new_player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for item in drawable:
            item.draw(screen)
        log_state()

        pygame.display.flip()

    print(f"Starting Asteroids with pygame version {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
