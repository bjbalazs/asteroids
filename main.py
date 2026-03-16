import pygame
import sys
from player import Player
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import CircleShape
from shot import Shot

def main():
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	dt = 0
	#groups
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	#containers
	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)	
	AsteroidField.containers = (updatable)
	Shot.containers = (shots, updatable, drawable)

	#objects
	asteroid_field = AsteroidField()
	
	player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
	
	while True:
		log_state()

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		
		for shot in shots:
			for asteroid in asteroids:
				if shot.collides_with(asteroid):
					log_event("asteroid_shot")
					shot.kill()
					asteroid.split()
		updatable.update(dt)
	
		for obj in asteroids:
			if obj.collides_with(player):
				log_event("player_hit")
				print("Game over!")
				sys.exit()

		screen.fill("black")

		for obj in drawable:
			obj.draw(screen)

		pygame.display.flip()
        
		#limits framerate to 60 FPS
		dt = clock.tick(60) / 1000.0


if __name__ == "__main__":
    main()
