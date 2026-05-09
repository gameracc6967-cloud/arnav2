import re

with open('/Users/vyaas310/Desktop/Arnav/style.css', 'r') as f:
    css = f.read()

# Replace .projects-grid
css = re.sub(r'\.projects-grid\s*\{[\s\S]*?\}', '''\.projects-grid {
    position: relative;
    width: 100%;
    max-width: 380px;
    height: 600px;
    margin: 0 auto;
    perspective: 1000px;
}''', css, 1)

# Modify .project-card
css = re.sub(r'\.project-card\s*\{[\s\S]*?\}', '''\.project-card {
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 24px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    backdrop-filter: blur(10px);
    transform-origin: 50% 100%;
    cursor: grab;
    user-select: none;
    touch-action: none;
    box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    transition: transform 0.4s ease, opacity 0.4s ease, box-shadow 0.4s ease;
}
.project-card.dragging {
    cursor: grabbing;
    transition: none !important;
}
.project-card.swiped {
    pointer-events: none;
}''', css, 1)

with open('/Users/vyaas310/Desktop/Arnav/style.css', 'w') as f:
    f.write(css)

