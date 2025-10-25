from PIL import Image, ImageDraw
import os

# Create output directory if it doesn't exist
output_dir = "web/www/icon"
os.makedirs(output_dir, exist_ok=True)

# Define green color scheme
green_dark = (45, 80, 22)      # #2d5016
green_main = (74, 124, 46)     # #4a7c2e
green_light = (90, 140, 58)    # #5a8c3a
green_bright = (120, 180, 80)  # #78b450

# Create 32x32 favicon
size_32 = (32, 32)
img_32 = Image.new('RGBA', size_32, (0, 0, 0, 0))
draw_32 = ImageDraw.Draw(img_32)

# Draw a green circle with gradient effect
draw_32.ellipse([2, 2, 30, 30], fill=green_main, outline=green_dark, width=2)
draw_32.ellipse([6, 6, 26, 26], fill=green_light, outline=green_main, width=1)
draw_32.ellipse([10, 10, 22, 22], fill=green_bright, outline=green_light, width=1)

# Add a "G" letter in the center
draw_32.text((11, 8), "G", fill=(255, 255, 255))

# Save 32x32
img_32.save(os.path.join(output_dir, "favicon-32x32.png"))

# Create 16x16 favicon
size_16 = (16, 16)
img_16 = Image.new('RGBA', size_16, (0, 0, 0, 0))
draw_16 = ImageDraw.Draw(img_16)

# Draw a simpler green circle for 16x16
draw_16.ellipse([1, 1, 15, 15], fill=green_main, outline=green_dark, width=1)
draw_16.ellipse([3, 3, 13, 13], fill=green_light, outline=green_main, width=1)

# Save 16x16
img_16.save(os.path.join(output_dir, "favicon-16x16.png"))

# Create 180x180 apple touch icon
size_180 = (180, 180)
img_180 = Image.new('RGBA', size_180, (0, 0, 0, 0))
draw_180 = ImageDraw.Draw(img_180)

# Draw a green circle with gradient effect
draw_180.ellipse([10, 10, 170, 170], fill=green_main, outline=green_dark, width=5)
draw_180.ellipse([30, 30, 150, 150], fill=green_light, outline=green_main, width=3)
draw_180.ellipse([50, 50, 130, 130], fill=green_bright, outline=green_light, width=2)

# Save 180x180
img_180.save(os.path.join(output_dir, "apple-touch-icon.png"))

# Create main favicon.png (64x64)
size_64 = (64, 64)
img_64 = Image.new('RGBA', size_64, (0, 0, 0, 0))
draw_64 = ImageDraw.Draw(img_64)

# Draw a green circle with gradient effect
draw_64.ellipse([4, 4, 60, 60], fill=green_main, outline=green_dark, width=3)
draw_64.ellipse([12, 12, 52, 52], fill=green_light, outline=green_main, width=2)
draw_64.ellipse([20, 20, 44, 44], fill=green_bright, outline=green_light, width=1)

# Save 64x64
img_64.save(os.path.join(output_dir, "favicon.png"))

# Create 192x192 android chrome icon
size_192 = (192, 192)
img_192 = Image.new('RGBA', size_192, (0, 0, 0, 0))
draw_192 = ImageDraw.Draw(img_192)

# Draw a green circle with gradient effect
draw_192.ellipse([10, 10, 182, 182], fill=green_main, outline=green_dark, width=5)
draw_192.ellipse([32, 32, 160, 160], fill=green_light, outline=green_main, width=4)
draw_192.ellipse([54, 54, 138, 138], fill=green_bright, outline=green_light, width=3)

# Save 192x192
img_192.save(os.path.join(output_dir, "android-chrome-192x192.png"))

print("Green-themed favicons created successfully!")
print("Created files:")
print("  - favicon-16x16.png")
print("  - favicon-32x32.png")
print("  - favicon.png (64x64)")
print("  - apple-touch-icon.png (180x180)")
print("  - android-chrome-192x192.png (192x192)")