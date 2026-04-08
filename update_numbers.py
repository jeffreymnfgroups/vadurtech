import os
import glob
import re

dir_path = "c:/Users/Jeffrey/Downloads/web-agency-main/web-agency-main"

html_files = glob.glob(os.path.join(dir_path, "**/*.html"), recursive=True)

replacements = {
    r"tel:\+60312345678": "tel:+601151121248",
    r"tel:\+2565862169581": "tel:+601151121248",
    r"\+60 3 1234 5678": "+60 11-5112 1248",
    r"\+\(256\) 58621-69581": "+60 11-5112 1248",
    r"https://wa\.me/60312345678": "https://wa.me/601151121248"
}

count_files = 0

for file_path in html_files:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    new_content = content
    for old, new in replacements.items():
        new_content = re.sub(old, new, new_content)

    if new_content != content:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        count_files += 1

print(f"Updated numbers in {count_files} files.")
