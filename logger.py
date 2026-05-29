from djitellopy import Tello
import pygame
import csv
import time

# --- STEP 1: INITIALIZE ---
pygame.init()
# Ek choti window banegi, is par click karke hi keys kaam karengi
win = pygame.display.set_mode((400, 400)) 

tello = Tello()
tello.connect()
print(f"Battery Life: {tello.get_battery()}%")

# --- STEP 2: LOGGING SETUP ---
with open('smart_log.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Time", "Battery", "Height", "Temp"])

    print("--- Press 'T' to Takeoff, 'L' to Land ---")
    
    start_time = time.time()
    run = True
    
    while run:
        # Default speed 0 (Rukha hua)
        lr, fb, ud, yv = 0, 0, 0, 0
        speed = 60 # Tu ise 100 tak badha sakta hai
        
        # Keyboard Events check karo
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        keys = pygame.key.get_pressed()

        # --- CONTROLS LOGIC ---
        
        # 1. Takeoff aur Land
        if keys[pygame.K_t]: tello.takeoff()
        if keys[pygame.K_l]: 
            tello.land()
            run = False

        # 2. Aage/Peeche/Left/Right (Arrow Keys)
        if keys[pygame.K_LEFT]:  lr = -speed
        elif keys[pygame.K_RIGHT]: lr = speed
        
        if keys[pygame.K_UP]:    fb = speed
        elif keys[pygame.K_DOWN]:  fb = -speed

        # 3. Upar/Niche (W and S)
        if keys[pygame.K_w]:     ud = speed
        elif keys[pygame.K_s]:     ud = -speed

        # 4. Rotate/Yaw (A and D)
        if keys[pygame.K_a]:     yv = -speed
        elif keys[pygame.K_d]:     yv = speed

        # --- DRONE KO COMMAND BHEJO ---
        tello.send_rc_control(lr, fb, ud, yv)

        # --- LOG DATA ---
        current_time = round(time.time() - start_time, 2)
        writer.writerow([current_time, tello.get_battery(), tello.get_height(), tello.get_temperature()])
        
        # Screen refresh aur chota delay (CPU load kam karne ke liye)
        pygame.display.update()
        time.sleep(0.05) 

print("Flight Success! Check 'smart_log.csv' for data.")