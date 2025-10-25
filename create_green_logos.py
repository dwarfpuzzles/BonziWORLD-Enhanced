from PIL import Image, ImageDraw, ImageFont
import os

# Define green color scheme
green_dark = (45, 80, 22)      # #2d5016
green_main = (74, 124, 46)     # #4a7c2e
green_light = (90, 140, 58)    # #5a8c3a
green_bright = (120, 180, 80)  # #78b450
green_very_bright = (150, 220, 100)  # #96dc64

# Create desktop logo (similar to original size)
def create_desktop_logo():
    width, height = 256, 64
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a green globe/circle on the left
    globe_x, globe_y = 32, 32
    globe_radius = 28
    
    # Outer glow
    draw.ellipse([globe_x - globe_radius - 2, globe_y - globe_radius - 2, 
                  globe_x + globe_radius + 2, globe_y + globe_radius + 2], 
                 fill=green_dark)
    
    # Main globe
    draw.ellipse([globe_x - globe_radius, globe_y - globe_radius, 
                  globe_x + globe_radius, globe_y + globe_radius], 
                 fill=green_main)
    
    # Highlight
    draw.ellipse([globe_x - globe_radius + 8, globe_y - globe_radius + 8, 
                  globe_x + globe_radius - 8, globe_y + globe_radius - 8], 
                 fill=green_light)
    
    # Inner highlight
    draw.ellipse([globe_x - 10, globe_y - 10, globe_x + 10, globe_y + 10], 
                 fill=green_bright)
    
    # Draw orbit ring
    draw.ellipse([globe_x - globe_radius - 8, globe_y - 5, 
                  globe_x + globe_radius + 8, globe_y + 5], 
                 outline=green_bright, width=3)
    
    # Try to add text (will be basic without custom font)
    try:
        # Try to use a default font
        font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Draw "GreenWORLD" text
    text_x = 75
    draw.text((text_x, 15), "GreenWORLD", fill=green_bright, font=font_large)
    draw.text((text_x + 5, 42), "Enhanced", fill=green_light, font=font_small)
    
    img.save("web/www/img/desktop/logo.png")
    print("Created desktop logo: web/www/img/desktop/logo.png")

# Create login logo (larger version)
def create_login_logo():
    width, height = 512, 128
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a green globe/circle on the left
    globe_x, globe_y = 64, 64
    globe_radius = 50
    
    # Outer glow
    draw.ellipse([globe_x - globe_radius - 4, globe_y - globe_radius - 4, 
                  globe_x + globe_radius + 4, globe_y + globe_radius + 4], 
                 fill=green_dark)
    
    # Main globe
    draw.ellipse([globe_x - globe_radius, globe_y - globe_radius, 
                  globe_x + globe_radius, globe_y + globe_radius], 
                 fill=green_main)
    
    # Highlight
    draw.ellipse([globe_x - globe_radius + 15, globe_y - globe_radius + 15, 
                  globe_x + globe_radius - 15, globe_y + globe_radius - 15], 
                 fill=green_light)
    
    # Inner highlight
    draw.ellipse([globe_x - 18, globe_y - 18, globe_x + 18, globe_y + 18], 
                 fill=green_bright)
    
    # Draw orbit ring
    draw.ellipse([globe_x - globe_radius - 12, globe_y - 8, 
                  globe_x + globe_radius + 12, globe_y + 8], 
                 outline=green_bright, width=5)
    
    # Try to add text
    try:
        font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Draw "GreenWORLD" text
    text_x = 140
    draw.text((text_x, 25), "GreenWORLD", fill=green_bright, font=font_large)
    draw.text((text_x + 10, 80), "Enhanced", fill=green_light, font=font_small)
    
    img.save("web/www/img/logon/logo.png")
    print("Created login logo: web/www/img/logon/logo.png")

# Create mobile login logo (smaller version)
def create_mobile_login_logo():
    width, height = 320, 80
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a green globe/circle on the left
    globe_x, globe_y = 40, 40
    globe_radius = 32
    
    # Outer glow
    draw.ellipse([globe_x - globe_radius - 2, globe_y - globe_radius - 2, 
                  globe_x + globe_radius + 2, globe_y + globe_radius + 2], 
                 fill=green_dark)
    
    # Main globe
    draw.ellipse([globe_x - globe_radius, globe_y - globe_radius, 
                  globe_x + globe_radius, globe_y + globe_radius], 
                 fill=green_main)
    
    # Highlight
    draw.ellipse([globe_x - globe_radius + 10, globe_y - globe_radius + 10, 
                  globe_x + globe_radius - 10, globe_y + globe_radius - 10], 
                 fill=green_light)
    
    # Inner highlight
    draw.ellipse([globe_x - 12, globe_y - 12, globe_x + 12, globe_y + 12], 
                 fill=green_bright)
    
    # Draw orbit ring
    draw.ellipse([globe_x - globe_radius - 8, globe_y - 5, 
                  globe_x + globe_radius + 8, globe_y + 5], 
                 outline=green_bright, width=3)
    
    # Try to add text
    try:
        font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Draw "GreenWORLD" text
    text_x = 90
    draw.text((text_x, 18), "GreenWORLD", fill=green_bright, font=font_large)
    draw.text((text_x + 5, 50), "Enhanced", fill=green_light, font=font_small)
    
    img.save("web/www/img/logon/logo.mobile.png")
    print("Created mobile login logo: web/www/img/logon/logo.mobile.png")

# Create all logos
create_desktop_logo()
create_login_logo()
create_mobile_login_logo()

print("\nAll green-themed logos created successfully!")