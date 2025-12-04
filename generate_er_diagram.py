from PIL import Image, ImageDraw, ImageFont
import os

# Create image
width, height = 800, 600
img = Image.new('RGB', (width, height), color='white')
draw = ImageDraw.Draw(img)

# Try to use a larger font, fallback to default if not available
try:
    title_font = ImageFont.truetype("arial.ttf", 24)
    header_font = ImageFont.truetype("arial.ttf", 18)
    text_font = ImageFont.truetype("arial.ttf", 14)
except:
    try:
        title_font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 24)
        header_font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 18)
        text_font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 14)
    except:
        title_font = ImageFont.load_default()
        header_font = ImageFont.load_default()
        text_font = ImageFont.load_default()

# Title
title = "Contact Directory System - ER Diagram"
title_bbox = draw.textbbox((0, 0), title, font=title_font)
title_width = title_bbox[2] - title_bbox[0]
draw.text(((width - title_width) // 2, 20), title, fill='black', font=title_font)

# Draw the CONTACTS table box
table_x = 100
table_y = 100
table_width = 600
table_height = 400

# Table header
draw.rectangle([table_x, table_y, table_x + table_width, table_y + 50], 
               fill='#4A90E2', outline='black', width=2)
draw.text((table_x + 20, table_y + 15), "CONTACTS", fill='white', font=header_font)

# Table body
draw.rectangle([table_x, table_y + 50, table_x + table_width, table_y + table_height], 
               fill='#F0F0F0', outline='black', width=2)

# Draw fields
fields = [
    ("id", "INT", "PRIMARY KEY, AUTO_INCREMENT"),
    ("name", "VARCHAR(100)", ""),
    ("phone", "VARCHAR(50)", ""),
    ("email", "VARCHAR(100)", ""),
    ("group_name", "VARCHAR(50)", "")
]

y_offset = table_y + 70
for i, (field_name, data_type, constraints) in enumerate(fields):
    # Draw separator line
    if i > 0:
        draw.line([table_x + 10, y_offset - 10, table_x + table_width - 10, y_offset - 10], 
                 fill='black', width=1)
    
    # Field name (bold/primary key indicator)
    if field_name == "id":
        field_text = f"🔑 {field_name}"
        draw.text((table_x + 20, y_offset), field_text, fill='#2E7D32', font=text_font)
    else:
        draw.text((table_x + 20, y_offset), field_name, fill='black', font=text_font)
    
    # Data type
    type_x = table_x + 200
    draw.text((type_x, y_offset), data_type, fill='#666666', font=text_font)
    
    # Constraints
    if constraints:
        const_x = table_x + 350
        draw.text((const_x, y_offset), constraints, fill='#D32F2F', font=text_font)
    
    y_offset += 50

# Add legend
legend_y = table_y + table_height + 30
draw.text((table_x, legend_y), "Legend:", fill='black', font=header_font)
draw.text((table_x, legend_y + 30), "🔑 = Primary Key", fill='#2E7D32', font=text_font)
draw.text((table_x + 200, legend_y + 30), "Blue = Table Header", fill='#4A90E2', font=text_font)
draw.text((table_x + 400, legend_y + 30), "Red = Constraints", fill='#D32F2F', font=text_font)

# Save image
img.save('ER_Diagram.png')
print("ER Diagram image created: ER_Diagram.png")

