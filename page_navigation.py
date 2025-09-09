import pyautogui
import time 



time.sleep(5)
try:
    mainButton = pyautogui.locateOnScreen("linkedin/mainlogo.png")
    pyautogui.moveTo(mainButton, duration=1.2)
    pyautogui.click()

    time.sleep(5)

    # threeDots = pyautogui.locateOnScreen("linkedin/3DOTCLOSE.png")
    pyautogui.moveTo(1310, 485, duration=1.2)
    pyautogui.click()
except Exception as e:
    print(f"No main button found {e}")
