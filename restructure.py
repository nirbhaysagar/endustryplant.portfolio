import re

with open('preview.html', 'r', encoding='utf-8') as f:
    content = f.read()

def replacer(match):
    # match.group(1): classes (e.g. "project-card large")
    # match.group(2): data-category
    # match.group(3): a tag href and attrs
    # match.group(4): project-visual classes
    # match.group(5): visual content (including label)
    # match.group(6): project-meta content
    # match.group(7): h3 title
    # match.group(8): p description

    visual_classes = match.group(4)
    visual_content = match.group(5)
    
    # Remove visual-label from visual_content
    visual_content = re.sub(r'<div class="visual-label">.*?</div>', '', visual_content, flags=re.DOTALL)
    
    # meta content needs to be stacked, but it's already a string of spans.
    meta_content = match.group(6)
    title = match.group(7)
    desc = match.group(8)
    
    href_attrs = match.group(3)
    data_cat = match.group(2)
    
    new_html = f'''                <article class="project-card" data-category="{data_cat}">
                    <a {href_attrs} class="project-link">
                        <div class="{visual_classes}">
{visual_content}                        </div>
                        <div class="project-info">
                            <div class="info-top">
                                <h3>{title}</h3>
                                <p>{desc}</p>
                            </div>
                            <div class="info-bottom">
                                <div class="project-meta">
                                    {meta_content.strip()}
                                </div>
                                <span class="explore-btn">Explore</span>
                            </div>
                        </div>
                    </a>
                </article>'''
    return new_html

pattern = re.compile(
    r'<article class="(project-card[^"]*)" data-category="([^"]*)">\s*<a (href=[^>]*) class="project-link">\s*<div class="(project-visual[^"]*)">(.*?)</div>\s*<div class="project-meta">(.*?)</div>\s*<div class="project-bottom">\s*<h3>(.*?)</h3><span class="arrow">↗</span>\s*</div>\s*<p>(.*?)</p>\s*</a>\s*</article>',
    re.DOTALL
)

new_content, count = pattern.subn(replacer, content)

with open('preview.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f"Replacement complete. Replaced {count} instances.")
