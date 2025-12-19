import pygame
import cv2
import mediapipe as mp
import numpy as np
import random
import sys

# --------------------
# PYGAME
# --------------------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("GALAXY SHOOTER AR 🚀")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
RED = (255, 80, 80)
BLUE = (120, 200, 255)
GREEN = (0, 255, 0)
PURPLE = (120, 0, 255)

# --------------------
# CAMERA & MEDIAPIPE
# --------------------
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)

finger_x = WIDTH // 2
finger_y = HEIGHT // 2

# --------------------
# STAR BACKGROUND
# --------------------
stars = [[random.randint(0, WIDTH), random.randint(0, HEIGHT)] for _ in range(80)]

# --------------------
# OBJECTS
# --------------------
bullets = []
enemies = []

class Bullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = 14

    def move(self):
        self.y -= self.speed

    def draw(self):
        pygame.draw.circle(screen, (0, 255, 255), (self.x, self.y), 6)
        pygame.draw.circle(screen, WHITE, (self.x, self.y), 3)

class Enemy:
    def __init__(self):
        self.x = random.randint(40, WIDTH - 40)
        self.y = -40
        self.speed = random.randint(2, 4)

    def move(self):
        self.y += self.speed

    def draw(self):
        pygame.draw.rect(screen, RED, (self.x, self.y, 40, 40))
        pygame.draw.rect(screen, WHITE, (self.x, self.y, 40, 40), 2)

def collide(b, e):
    return abs(b.x - (e.x + 20)) < 25 and abs(b.y - (e.y + 20)) < 25

# --------------------
# MAIN LOOP
# --------------------
frame_count = 0
running = True

while running:
    clock.tick(30)
    frame_count += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # CAMERA
    ret, frame = cap.read()
    if not ret:
        continue

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        hand = result.multi_hand_landmarks[0]
        fx = hand.landmark[8].x
        fy = hand.landmark[8].y

        # 🔥 SENKRON DÜZELTME
        finger_x = int((1 - fx) * WIDTH)
        finger_y = int(fy * HEIGHT)

        cv2.circle(frame,
                   (int(fx * frame.shape[1]), int(fy * frame.shape[0])),
                   10, (0, 255, 0), -1)

    # CAMERA BACKGROUND
    cam = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    cam = np.rot90(cam)
    cam = pygame.surfarray.make_surface(cam)
    cam = pygame.transform.scale(cam, (WIDTH, HEIGHT))
    screen.blit(cam, (0, 0))

    # GALAXY STARS
    for star in stars:
        star[1] += 1
        if star[1] > HEIGHT:
            star[1] = 0
            star[0] = random.randint(0, WIDTH)
        pygame.draw.circle(screen, WHITE, star, 2)

    # PLAYER
    player_y = HEIGHT - 60
    pygame.draw.rect(screen, BLUE, (finger_x - 30, player_y, 60, 20))
    pygame.draw.rect(screen, WHITE, (finger_x - 30, player_y, 60, 20), 2)

    # SHOOT
    if frame_count % 7 == 0:
        bullets.append(Bullet(finger_x, player_y))

    for b in bullets[:]:
        b.move()
        b.draw()
        if b.y < 0:
            bullets.remove(b)

    if frame_count % 35 == 0:
        enemies.append(Enemy())

    for e in enemies[:]:
        e.move()
        e.draw()
        if e.y > HEIGHT:
            running = False

        for b in bullets[:]:
            if collide(b, e):
                bullets.remove(b)
                enemies.remove(e)
                break

    pygame.display.update()

# CLEAN
cap.release()
pygame.quit()
sys.exit()
