import pyautogui
import time 
import math 

# pyautogui.alert("locate your drawing area")
time.sleep(5)
# distance = 310

# while distance > 0:
#     pyautogui.drag(distance, 0, duration=0.5)  # To the right
#     distance = distance - 10
#     pyautogui.drag(0, distance, duration=0.5)  # To the bottom
#     pyautogui.drag(-distance, 0, duration=0.5) # to the left 
#     distance = distance - 10
#     pyautogui.drag(0, -distance, duration=0.5) # to the top 

# draw a face 
# Draw a house (square body + triangle roof) and a window
# number_of_houses = 3
# while number_of_houses > 0:

#     house_size = 200  # width and height of the house body
#     roof_height = 100  # height of the roof
#     window_size = 30   # width and height of the window
#     door_size = 50   # width and height of the door


#     start_x, start_y = pyautogui.position()  # starting point

#     # Draw the square (house body)
#     pyautogui.drag(house_size, 0, duration=0.5)      # right
#     pyautogui.drag(0, house_size, duration=0.5)      # down
#     pyautogui.drag(-house_size, 0, duration=0.5)     # left
#     pyautogui.drag(0, -house_size, duration=0.5)     # up (back to start)

#     pyautogui.moveTo(start_x-20, start_y)
#     # Draw the roof (triangle)
#     pyautogui.drag(house_size // 4, -30, duration=0.5)  # up to roof peak
#     pyautogui.drag(150, 0, duration=0.5)  # down to roof peak
#     pyautogui.drag(house_size // 4, 30, duration=0.5)   # down to top-right corner
#     pyautogui.drag(-(house_size+48), 0, duration=0.5)                 # back to top-left corner

#     pyautogui.moveTo(start_x, start_y)
#     # Draw a window on the house (centered on the left half of the house)
#     # Move to window top-left
#     pyautogui.moveRel(house_size // 6, house_size // 6, duration=0.2)
#     # Draw window square
#     pyautogui.drag(window_size, 0, duration=0.3)      # right
#     pyautogui.drag(0, window_size, duration=0.3)      # down
#     pyautogui.drag(-window_size, 0, duration=0.3)     # left
#     pyautogui.drag(0, -window_size, duration=0.3)     # up (back to window start)
#     # Move back to house top-left corner for further drawing if needed
#     pyautogui.moveRel(-house_size // 3, -house_size // 3, duration=0.2)

#     # Draw a door on the house
#     pyautogui.moveRel(house_size // 1.6, house_size // 3, duration=0.2)
#     pyautogui.drag(door_size, 0, duration=0.3)      # right
#     pyautogui.drag(0, door_size+100, duration=0.3)      # down
#     pyautogui.drag(-door_size, 0, duration=0.3)     # left
#     pyautogui.drag(0, -(door_size+100), duration=0.3)     # up (back to door start)

#     # move to the next house 
#     pyautogui.moveTo(start_x+300, start_y)
#     number_of_houses -= 1



# draw a portrait of obama 
def draw_obama_portrait():
    """
    Draws a simplified Obama portrait using PyAutoGUI
    Make sure to have a drawing application open (like MS Paint, Photoshop, etc.)
    """

    # Get screen size
    screen_width, screen_height = pyautogui.size()
    
    # Starting position (center of screen)
    start_x = screen_width // 2
    start_y = screen_height // 2 - 100

    # Starting position (center of screen)
    # start_x, start_y = pyautogui.position()
    
    print("Starting Obama portrait drawing in 3 seconds...")
    print("Make sure your drawing application is open and ready!")
    time.sleep(3)
    
    # Move to starting position
    pyautogui.moveTo(start_x, start_y)
    
    # Draw face outline (oval)
    print("Drawing face outline...")
    pyautogui.drag(0, -80, duration=0.5)  # Top of head
    pyautogui.drag(30, -20, duration=0.3)
    pyautogui.drag(40, 0, duration=0.3)
    pyautogui.drag(30, 20, duration=0.3)
    pyautogui.drag(20, 40, duration=0.3)
    pyautogui.drag(10, 40, duration=0.3)
    pyautogui.drag(0, 30, duration=0.3)   # Chin
    pyautogui.drag(-10, 40, duration=0.3)
    pyautogui.drag(-20, 40, duration=0.3)
    pyautogui.drag(-30, 20, duration=0.3)
    pyautogui.drag(-40, 0, duration=0.3)
    pyautogui.drag(-30, -20, duration=0.3)
    pyautogui.drag(0, -80, duration=0.5)  # Back to start
    
    # Draw left eye
    print("Drawing left eye...")
    pyautogui.moveTo(start_x - 25, start_y - 20)
    pyautogui.drag(15, -3, duration=0.2)
    pyautogui.drag(10, 3, duration=0.2)
    pyautogui.drag(5, 8, duration=0.2)
    pyautogui.drag(-5, 8, duration=0.2)
    pyautogui.drag(-10, 3, duration=0.2)
    pyautogui.drag(-15, -3, duration=0.2)
    
    # Draw left eyeball
    pyautogui.moveTo(start_x - 15, start_y - 15)
    pyautogui.drag(8, 0, duration=0.1)
    pyautogui.drag(0, 8, duration=0.1)
    pyautogui.drag(-8, 0, duration=0.1)
    pyautogui.drag(0, -8, duration=0.1)
    
    # Draw right eye
    print("Drawing right eye...")
    pyautogui.moveTo(start_x + 25, start_y - 20)
    pyautogui.drag(-15, -3, duration=0.2)
    pyautogui.drag(-10, 3, duration=0.2)
    pyautogui.drag(-5, 8, duration=0.2)
    pyautogui.drag(5, 8, duration=0.2)
    pyautogui.drag(10, 3, duration=0.2)
    pyautogui.drag(15, -3, duration=0.2)
    
    # Draw right eyeball
    pyautogui.moveTo(start_x + 15, start_y - 15)
    pyautogui.drag(-8, 0, duration=0.1)
    pyautogui.drag(0, 8, duration=0.1)
    pyautogui.drag(8, 0, duration=0.1)
    pyautogui.drag(0, -8, duration=0.1)
    
    # Draw nose
    print("Drawing nose...")
    pyautogui.moveTo(start_x - 5, start_y + 5)
    pyautogui.drag(5, 15, duration=0.3)
    pyautogui.drag(5, -5, duration=0.2)
    pyautogui.moveTo(start_x - 8, start_y + 20)
    pyautogui.drag(16, 0, duration=0.2)
    
    # Draw mouth
    print("Drawing mouth...")
    pyautogui.moveTo(start_x - 20, start_y + 45)
    pyautogui.drag(8, 5, duration=0.2)
    pyautogui.drag(12, 2, duration=0.2)
    pyautogui.drag(12, -2, duration=0.2)
    pyautogui.drag(8, -5, duration=0.2)
    
    # Draw ears
    print("Drawing ears...")
    # Left ear
    pyautogui.moveTo(start_x - 50, start_y - 10)
    pyautogui.drag(-10, 0, duration=0.2)
    pyautogui.drag(-5, 10, duration=0.2)
    pyautogui.drag(0, 20, duration=0.2)
    pyautogui.drag(5, 10, duration=0.2)
    pyautogui.drag(10, 0, duration=0.2)
    
    # Right ear
    pyautogui.moveTo(start_x + 50, start_y - 10)
    pyautogui.drag(10, 0, duration=0.2)
    pyautogui.drag(5, 10, duration=0.2)
    pyautogui.drag(0, 20, duration=0.2)
    pyautogui.drag(-5, 10, duration=0.2)
    pyautogui.drag(-10, 0, duration=0.2)
    
    # Draw hair outline
    print("Drawing hair...")
    pyautogui.moveTo(start_x - 30, start_y - 80)
    pyautogui.drag(15, -15, duration=0.3)
    pyautogui.drag(30, -5, duration=0.3)
    pyautogui.drag(30, 5, duration=0.3)
    pyautogui.drag(15, 15, duration=0.3)
    
    # Draw eyebrows
    print("Drawing eyebrows...")
    # Left eyebrow
    pyautogui.moveTo(start_x - 30, start_y - 35)
    pyautogui.drag(20, -5, duration=0.2)
    
    # Right eyebrow
    pyautogui.moveTo(start_x + 10, start_y - 40)
    pyautogui.drag(20, 5, duration=0.2)
    
    # Draw neck
    print("Drawing neck...")
    pyautogui.moveTo(start_x - 15, start_y + 80)
    pyautogui.drag(0, 30, duration=0.3)
    pyautogui.moveTo(start_x + 15, start_y + 80)
    pyautogui.drag(0, 30, duration=0.3)
    
    print("Obama portrait drawing complete!")



# draw_obama_portrait()



# A fail-safe to stop the script by moving the mouse to a corner.
pyautogui.FAILSAFE = True

print("Script starting in 5 seconds...")
print("Switch to your drawing application now (e.g., MS Paint).")
time.sleep(5)

# Get the starting position from the current mouse location.
# You will have 5 seconds to move your mouse to the canvas.
start_x, start_y = pyautogui.position()
print(f"Drawing started at: ({start_x}, {start_y})")

# Set the duration for mouse movements to control drawing speed.
pyautogui.PAUSE = 0.1

try:
    # --- 1. Draw the Head (Circle) ---
    # The 'tween' makes the drawing motion smoother.
    radius = 50
    pyautogui.moveTo(start_x, start_y, duration=0.1) # Move to starting point of circle
    pyautogui.mouseDown()
    
    # Draw a circle by moving the mouse in small steps along its circumference.
    for i in range(361):
        angle_rad = math.radians(i)
        x = start_x + radius * math.cos(angle_rad)
        y = start_y + radius * math.sin(angle_rad)
        pyautogui.dragTo(x, y, duration=0.001) # Use dragTo to draw while moving
        
    pyautogui.mouseUp()

    # --- 2. Draw the Torso (Vertical Line) ---
    # Move to the bottom of the head to start the torso.
    torso_start_x = start_x
    torso_start_y = start_y + radius
    torso_length = 150
    
    pyautogui.moveTo(torso_start_x, torso_start_y)
    pyautogui.drag(0, torso_length, duration=0.5) # Drag down to draw the body

    # --- 3. Draw the Legs (Two Diagonal Lines) ---
    leg_length = 100
    leg_angle = 45 # Angle from the vertical torso line
    
    # Left Leg
    pyautogui.drag(-leg_length, leg_length, duration=0.5)
    
    # Right Leg
    # Move back to the bottom of the torso without drawing.
    pyautogui.moveTo(torso_start_x, torso_start_y + torso_length)
    pyautogui.drag(leg_length, leg_length, duration=0.5)

    # --- 4. Draw the Arms (Two Diagonal Lines) ---
    # Move to the shoulder area (partway down the torso)
    shoulder_y = torso_start_y + 40
    pyautogui.moveTo(torso_start_x, shoulder_y)
    
    arm_length = 80
    
    # Left Arm
    pyautogui.drag(-arm_length, -30, duration=0.5) # Drag up and to the left
    
    # Right Arm
    pyautogui.moveTo(torso_start_x, shoulder_y)
    pyautogui.drag(arm_length, -30, duration=0.5) # Drag up and to the right

    print("\nDrawing complete! ✅")

except pyautogui.FailSafeException:
    print("\nScript stopped by user (Fail-Safe triggered).")