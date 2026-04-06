import os
import re

def fix_content(content, filename):
    # 1. Fix Pages - remove Team/Team Details
    content = re.sub(r'<li><a href="team\.html">Team</a></li>\s*', '', content)
    content = re.sub(r'<li><a href="team-details\.html">Team Details</a></li>\s*', '', content)
    
    # 2. Fix Portfolio - make it a direct link to project.html
    # Handle dropdown version
    portfolio_dropdown_pattern = re.compile(r'<li class="menu-item-has-children[^>]*>\s*<a href="#">Portfolio</a>\s*<ul>.*?</ul>\s*</li>', re.DOTALL)
    is_portfolio_active = filename in ['project.html', 'project-details.html']
    portfolio_link = f' <li{" class=\"active\"" if is_portfolio_active else ""}><a href="project.html">Portfolio</a></li>'
    
    if portfolio_dropdown_pattern.search(content):
        content = portfolio_dropdown_pattern.sub(portfolio_link, content)
    
    # 3. Fix Services - direct link
    services_pattern = re.compile(r'<li class="menu-item-has-children[^>]*>\s*<a href="service\.html">Services</a>\s*<ul>.*?</ul>\s*</li>', re.DOTALL)
    def replace_services(match):
        is_active = filename in ['service.html', 'service-details.html']
        return f' <li{" class=\"active\"" if is_active else ""}><a href="service.html">Services</a></li>'
    content = services_pattern.sub(replace_services, content)

    # 4. Fix Blog - direct link
    blog_pattern = re.compile(r'<li class="menu-item-has-children[^>]*>\s*<a href="blog-grid\.html">Blog</a>\s*<ul>.*?</ul>\s*</li>', re.DOTALL)
    content = blog_pattern.sub('<li><a href="blog-grid.html">Blog</a></li>', content)

    # Ensure no duplicates if they were added manually or by previous script errors
    # (Checking for multiple Portfolio links adjacent to each other)
    content = re.sub(r'(<li><a href="project\.html">Portfolio</a></li>\s*)+', r'<li><a href="project.html">Portfolio</a></li>\n', content)

    return content

directory = '.'
for filename in os.listdir(directory):
    if filename.endswith('.html'):
        filepath = os.path.join(directory, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        new_content = fix_content(content, filename)
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Fixed {filename}")
