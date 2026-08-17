import re
import urllib.parse

with open('preview.html', 'r', encoding='utf-8') as f:
    content = f.read()

def replacer(match):
    # match.group(1): class (e.g. "project-visual rangoli")
    # match.group(2): inner content of project-visual
    # We need to find the title to make a nice placeholder
    # But since we are matching the whole project-card to get the title safely,
    # let's write a regex for the whole project-card again.
    pass

pattern = re.compile(
    r'(<article class="project-card"[^>]*>.*?<div class="(project-visual[^"]*)">)(.*?)(</div>\s*<div class="project-info">.*?<h3>)(.*?)(</h3>)',
    re.DOTALL
)

def replacer_full(match):
    prefix = match.group(1)
    visual_classes = match.group(2)
    old_visual_content = match.group(3)
    middle = match.group(4)
    title = match.group(5)
    suffix = match.group(6)
    
    # Generate placeholder URL
    encoded_title = urllib.parse.quote_plus(title)
    img_tag = f'\n                                <img src="https://placehold.co/800x480?text={encoded_title}" alt="{title} Screenshot" class="project-img">\n                            '
    
    return prefix + img_tag + middle + title + suffix

new_content, count = pattern.subn(replacer_full, content)

with open('preview.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f"Replacement complete. Replaced {count} instances.")
