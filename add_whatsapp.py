import os
import re

css_content = """
/* Floating WhatsApp Button */
.whatsapp-float {
    position: fixed;
    width: 60px;
    height: 60px;
    bottom: 120px;
    right: 50px;
    background-color: #25d366;
    color: #FFF;
    border-radius: 50px;
    text-align: center;
    font-size: 30px;
    box-shadow: 2px 2px 5px rgba(0,0,0,0.3);
    z-index: 1000;
    display: flex;
    align-items: center;
    justify-content: center;
    text-decoration: none;
    transition: all 0.3s ease;
}
.whatsapp-float:hover {
    background-color: #128C7E;
    color: #FFF;
    transform: scale(1.1);
}
@media only screen and (max-width: 767px) {
  .whatsapp-float {
      bottom: 90px;
      right: 20px;
      width: 50px;
      height: 50px;
      font-size: 25px;
  }
}
"""

html_snippet = """
        <!-- Floating WhatsApp Button -->
        <a href="https://wa.me/60312345678" target="_blank" class="whatsapp-float">
            <i class="fab fa-whatsapp"></i>
        </a>
"""

# Append CSS to main.css
css_path = os.path.join('assets', 'css', 'main.css')
if os.path.exists(css_path):
    with open(css_path, 'r', encoding='utf-8') as f:
        content = f.read()
    if "/* Floating WhatsApp Button */" not in content:
        with open(css_path, 'a', encoding='utf-8') as f:
            f.write("\n" + css_content + "\n")
        print("Added CSS to main.css")

# Insert HTML into all .html files right before </body>
directory = '.'
for filename in os.listdir(directory):
    if filename.endswith('.html'):
        filepath = os.path.join(directory, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if "<!-- Floating WhatsApp Button -->" not in content:
            # Replace </body> with html_snippet + </body>
            new_content = content.replace("</body>", html_snippet + "    </body>")
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Added WhatsApp HTML to {filename}")

