import requests
from PIL import Image, ImageDraw, ImageFont
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="Bild erzeugen und an OpenEPaperLink-AP hochladen")
    parser.add_argument("--mac", required=True, help="Ziel-MAC-Adresse, z. B. 00000197E5CB3B38")
    parser.add_argument("--apip", default="192.168.4.1", help="IP-Adresse des Access Points")
    parser.add_argument("--dither", type=int, choices=[0, 1], default=0, help="Dithering 0 oder 1")
    parser.add_argument("--font1", default="/System/Library/Fonts/Supplemental/Arial.ttf", help="Schriftdatei für Zeile 1")
    parser.add_argument("--font2", default="/System/Library/Fonts/Supplemental/Arial.ttf", help="Schriftdatei für Zeile 2")
    parser.add_argument("--font3", default="/System/Library/Fonts/Supplemental/3270Medium.ttf", help="Schriftdatei für Zeile 3")
    parser.add_argument("--width", default="296", help="Image breite")
    parser.add_argument("--height", default="128", help="Image breite")
    args = parser.parse_args()

    mac = args.mac
    dither = args.dither
    apip = args.apip

    # Create a new paletted image with indexed colors
    image = Image.new('P', (args.width, args.height))
    
    #image = Image.new('P', (384,184))
    
    # Define the color palette (white, black, red)
    palette = [
        255, 255, 255,  # white
        0, 0, 0,        # black
        255, 0, 0       # red
    ]
    
    # Assign the color palette to the image
    image.putpalette(palette)
    
    # Initialize the drawing context
    draw = ImageDraw.Draw(image)
    
    # Define the text lines
    line1 = 'OpenEPaperLink'
    line2 = 'Sidequest from shell'
    line3 = 'DONE!'
    
    # Define the fonts and sizes
    font_line1 = ImageFont.truetype(args.font1, size=36)  # Change the font file and size as per your preference
    font_line2 = ImageFont.truetype(args.font2, size=16)  # Change the font file and size as per your preference
    font_line3 = ImageFont.truetype(args.font3, size=16)
    
    # Calculate the text bounding boxes to get the text widths and heights
    text_bbox_line1 = draw.textbbox((0, 0), line1, font=font_line1)
    text_bbox_line2 = draw.textbbox((0, 0), line2, font=font_line2)
    text_bbox_line3 = draw.textbbox((0, 0), line3, font=font_line3);
    
    # Calculate the text positions to center the lines horizontally
    text_position_line1 = ((image.width - (text_bbox_line1[2] - text_bbox_line1[0])) // 2, 20)
    text_position_line2 = ((image.width - (text_bbox_line2[2] - text_bbox_line2[0])) // 2, 80)
    text_position_line3 = ((image.width - (text_bbox_line3[2] - text_bbox_line3[0])) // 2, 100)
    
    # Write the text on the image
    draw.text(text_position_line1, line1, fill=2, font=font_line1)  # Use palette index 1 for black color
    draw.text(text_position_line2, line2, fill=1, font=font_line2)  # Use palette index 2 for red color
    draw.text(text_position_line3, line3, fill=2, font=font_line3)
    
    # Convert the image to 24-bit RGB
    rgb_image = image.convert('RGB')
    
    # Save the image as JPEG with maximum quality
    image_path = 'output.jpg'
    rgb_image.save(image_path, 'JPEG', quality="maximum")
    
    # Prepare the HTTP POST request
    url = "http://" + apip + "/imgupload"
    payload = {"dither": dither, "mac": mac}  # Additional POST parameter
    files = {"file": open(image_path, "rb")}  # File to be uploaded

    # Send the HTTP POST request
    response = requests.post(url, data=payload, files=files)
    
    # Check the response status
    if response.status_code == 200:
        print("Image uploaded successfully!")
    else:
        print("Failed to upload the image.")
        
if __name__ == "__main__":
    main()
