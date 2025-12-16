from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time

#Setup capabilities
options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.device_name = "Android Emulator"
options.app_package = "com.miui.calculator"
options.app_activity = ".cal.CalculatorActivity"
options.no_reset = True
options.new_command_timeout = 3600

#Connect to Appium server
driver = webdriver.Remote("http://127.0.0.1:4723/wd/hub", options=options)
time.sleep(2)

#Click buttons (digits by text, operators by content-desc)
#TEST CASE 1
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("7")').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "plus").click()   
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("5")').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "equals").click() 

#Get result
result = driver.find_element(AppiumBy.ID, "com.miui.calculator:id/result").text
print("Calculation Result:", result)

#Click buttons (digits by text, operators by content-desc)
time.sleep(2)
#TEST CASE 2
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("9")').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "clear").click()   

time.sleep(2)
#Click buttons (digits by text, operators by content-desc)
#TEST CASE 3
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("6")').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "multiply").click()   
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("3")').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "equals").click() 

#Get result
result = driver.find_element(AppiumBy.ID, "com.miui.calculator:id/result").text
print("Calculation Result:", result)

time.sleep(2)
#Click buttons (digits by text, operators by content-disc)
#TEST CASE 3
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("9")').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "divide").click()   
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("3")').click()
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "equals").click() 

#Get result
result = driver.find_element(AppiumBy.ID, "com.miui.calculator:id/result").text
print("Calculation Result:", result)

#Clears the Calculator
time.sleep(3)
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "clear").click()   


#Waits and quit
time.sleep(5)
driver.quit()
