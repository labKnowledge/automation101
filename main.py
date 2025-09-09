# pip install pyautogui
import pyautogui
import time
import random

# pyautogui.click(400,400)
# pyautogui.press("enter")
# pyautogui.write("PyAutoGUI lets your Python scripts control the mouse and keyboard to automate interactions with other applications", interval=0.25)

# with pyautogui.hold("shift"):
#     pyautogui.press(['right', 'right','right', 'right', 'right'])


# Select All and Cut 
# pyautogui.hotkey("ctrl", "a")
# pyautogui.hotkey("ctrl", "x")



# Draw a square
pyautogui.alert("Locate the drawing app  and click Ok")
distance = 200 

while distance > 0:
    pyautogui.drag(distance, 0, duration=0.5) # move to the right 
    distance = distance - 10
    pyautogui.drag(0, distance, duration=0.5) # move down
    pyautogui.drag(-distance, 0, duration=0.5) # move to the left 
    distance = distance - 10
    pyautogui.drag(0, -distance, duration=0.5) # move up


# # Alert
# pyautogui.alert("Locate the page and click Ok")
# coordinate = None
# try:
#     coordinate = pyautogui.locateCenterOnScreen("likes.png")
# except:
#     print("No likes found")
#     coordinate = pyautogui.locateCenterOnScreen("likes2.png")
#     print(f"Likes found at {coordinate.x}, {coordinate.y}")
    

# if coordinate != None:
#     pyautogui.moveTo(coordinate.x, coordinate.y, 3)


#     # Simulate sending likes on TikTok Live by clicking rapidly with a short, random delay between each click
#     total_likes_to_send = 10000
#     for like_count in range(1, total_likes_to_send + 1):
#         stillOnLikeButton = pyautogui.position()
        
#         if stillOnLikeButton != coordinate:
#             pyautogui.alert("You moved the mouse away from the like button")
#             break

#         pyautogui.click()
#         time.sleep(random.uniform(0.32, 0.62))
#         print(f"Sent like #{like_count} of {total_likes_to_send}")













