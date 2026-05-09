import re

with open('/Users/vyaas310/Desktop/Arnav/style.css', 'r') as f:
    css = f.read()

# Remove pointer-events: none from .swiped
css = re.sub(r'\.project-card\.swiped\s*\{\s*pointer-events:\s*none;\s*\}', '', css)

with open('/Users/vyaas310/Desktop/Arnav/style.css', 'w') as f:
    f.write(css)

