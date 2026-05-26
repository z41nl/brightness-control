import screen_brightness_control as sbc

# 1. Get the current brightness
current_brightness = sbc.get_brightness()
print(f"Current brightness: {current_brightness}%")

# 2. Set brightness to 10%
sbc.set_brightness(10)
print("Brightness set to 10%")



# 3. If you have multiple monitors, you can target a specific one:
# sbc.set_brightness(75, display=0)
