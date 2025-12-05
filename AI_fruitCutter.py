import pygame
import math
import random
import time
import cv2
import mediapipe as mp

pygame.init()

# Screen
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("AI Fruit Cutter")

# FONT for score
font = pygame.font.Font(None, 40)

# Score variable
score = 0

# -------- FRUIT SPEED FIXED (FASTER) --------
fruit_speed = 1.8      # Increased speed
fruit_speed2 = 2.2
fruit_speed3 = 2.5

# Fruit 1
fruit1_image = pygame.image.load(r"D:\Btech\python project\pygamezip\pineapple.png")
fruit_x = random.randint(0,736)
fruit_y = random.randint(0,70)

# Fruit 2
fruit2_image = pygame.image.load(r"D:\Btech\python project\pygamezip\strawberry.png")
fruit2_x = random.randint(0,736)
fruit2_y = random.randint(0,70)
fruit2_start = time.time()
fruit2_delay = 0.8   # Faster

# Fruit 3
fruit3_image = pygame.image.load(r"D:\Btech\python project\pygamezip\apple.png")
fruit3_x = random.randint(0,736)
fruit3_y = random.randint(0,70)
fruit3_start = time.time()
fruit3_delay = 1.2   # Faster

# Slice trail list
trail = []

# SHORTER TRAIL (Fix)
TRAIL_LIMIT = 20     # Before was 80 → too long

# --- OPENCV + MEDIAPIPE HAND DETECTION ---
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils
cap = cv2.VideoCapture(0)

running = True
while running:
    screen.fill((0,0,0))

    # ---------- EVENT ----------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ---------- OPENCV HAND TRACKING ----------
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    h, w, c = frame.shape

    finger_x, finger_y = None, None

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(frame_rgb)

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            lm = handLms.landmark[8]   # index finger tip
            finger_x = int(lm.x * 800)
            finger_y = int(lm.y * 600)

    cv2.imshow("Finger Tracking", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        running = False


    # ---------- FRUIT MOVEMENT ----------
    fruit_y += fruit_speed
    if fruit_y >= 536:
        fruit_x = random.randint(0,736)
        fruit_y = random.randint(0,70)

    if time.time() - fruit2_start >= fruit2_delay:
        fruit2_y += fruit_speed2
        if fruit2_y >= 536:
            fruit2_x = random.randint(0,736)
            fruit2_y = random.randint(0,70)
            fruit2_start = time.time()

    if time.time() - fruit3_start >= fruit3_delay:
        fruit3_y += fruit_speed3
        if fruit3_y >= 536:
            fruit3_x = random.randint(0,736)
            fruit3_y = random.randint(0,70)
            fruit3_start = time.time()


    # Draw fruits
    screen.blit(fruit1_image, (fruit_x, fruit_y))
    screen.blit(fruit2_image, (fruit2_x, fruit2_y))
    screen.blit(fruit3_image, (fruit3_x, fruit3_y))


    # ---------- FINGER SWORD ----------
    if finger_x is not None:
        trail.append((finger_x, finger_y))

        # --- CUT DISTANCE INCREASED FOR BETTER DETECTION ---
        CUT_RANGE = 50

        distance1 = math.dist((fruit_x, fruit_y), (finger_x, finger_y))
        distance2 = math.dist((fruit2_x, fruit2_y), (finger_x, finger_y))
        distance3 = math.dist((fruit3_x, fruit3_y), (finger_x, finger_y))

        if distance1 < CUT_RANGE:
            score += 10
            fruit_x = random.randint(0,736)
            fruit_y = random.randint(0,70)

        if distance2 < CUT_RANGE:
            score += 15
            fruit2_x = random.randint(0,736)
            fruit2_y = random.randint(0,70)

        if distance3 < CUT_RANGE:
            score += 20
            fruit3_x = random.randint(0,736)
            fruit3_y = random.randint(0,70)


    # Maintain trail length (FASTER VANISH)
    if len(trail) > TRAIL_LIMIT:
        trail.pop(0)


    # Draw slicing trail (fades faster now)
    if len(trail) > 1:
        pygame.draw.lines(screen, (0,255,255), False, trail, 10)
        pygame.draw.lines(screen, (0,180,255), False, trail, 6)
        pygame.draw.lines(screen, (255,255,255), False, trail, 3)


    # SHOW SCORE
    score_text = font.render(f"Score: {score}", True, (255,255,255))
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()
cap.release()
cv2.destroyAllWindows()
