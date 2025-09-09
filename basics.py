import pyautogui


# get screen size 
print(f"Screen size: {pyautogui.size()}")

print(f"Current mouse position: {pyautogui.position()}")

#move the mouse to the 400, 300 position 
pyautogui.moveTo(400,300)

# move the mouse to the 600, 700 position with effect of motion 
pyautogui.moveTo(600, 700, 3)



