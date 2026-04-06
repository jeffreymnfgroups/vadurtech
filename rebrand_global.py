import os
import re

replacements = {
    r'Vadurtech - Web Agency HTML5 Template': 'Best IT Solutions in Malaysia | Vadurtech',
    r'info@agency\.com': 'info@vadurtech.com',
    r'info@example\.com': 'info@vadurtech.com',
    r'support@agency\.com': 'info@vadurtech.com',
    r'hello@acadu\.com': 'info@vadurtech.com',
    r'contact@yourdomain\.com': 'info@vadurtech.com',
    r'yourdomain\.com': 'vadurtech.com',
    r'vadurtechcontact@gmail\.com': 'info@vadurtech.com',
    r'tel:\+25821833118': 'tel:+60312345678',
    r'\+258 \(2183\) 3118': '+60 3 1234 5678',
    r'tel:\+01569896654': 'tel:+60312345678',
    r'\+01 569 896 654': '+60 3 1234 5678',
    r'tel:\+2585492153215': 'tel:+60312345678',
    r'\+258 \(549\) 2158 3215': '+60 3 1234 5678',
    r'tel:\+000123456789': 'tel:+60312345678',
    r'\+000 123 \(456\) 789': '+60 3 1234 5678',
    r'tel:\+65485965789': 'tel:+60312345678',
    r'\(?(\+65)\)? - 48596 - 5789': '+60 3 1234 5678',
    r'Amsterdam, 109-74': 'Kuala Lumpur, Malaysia',
    r'Valentin, Street Road 24, New York,': 'Kuala Lumpur, Malaysia',
    r'2690 Hilton Street Victoria Road, <br>New York, Canada': 'Kuala Lumpur, Malaysia',
    r'2589 Dorland Street Luke INUA <br> Berlin, Germany': 'Kuala Lumpur, Malaysia',
    r'Hutch Web Solutions': 'Vadurtech IT Solution',
    r'Centric aplications productize before front end vortals visualize front end is results and value added': 'Vadurtech IT Solution provides premium technology services including web development, e-commerce solutions, and digital transformation for businesses in Malaysia.',
    r'Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua\. Ut enim ad minim veniam, quis nostrud nisi ut aliquip ex ea commodo consequat\.': 'Vadurtech is a leading IT solution provider in Malaysia, specializing in high-impact digital products and branding to help local businesses thrive in the digital age.',
    r'<meta name="description" content="">': '<meta name="description" content="Vadurtech is a leading IT solution provider in Malaysia specializing in custom web design, e-commerce development, and digital transformation for businesses in Kuala Lumpur and beyond.">',
}

directory = '.'
for filename in os.listdir(directory):
    if filename.endswith('.html'):
        filepath = os.path.join(directory, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        new_content = content
        for pattern, replacement in replacements.items():
            new_content = re.sub(pattern, replacement, new_content)
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated {filename}")
