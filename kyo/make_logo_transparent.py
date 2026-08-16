"""Remove the near-white background from the brand logo via edge flood-fill."""
import os
from collections import deque

try:
    from PIL import Image
except ImportError:
    from pil import Image

BASE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(BASE, "static", "images", "kyo-logo.png")

im = Image.open(LOGO).convert("RGBA")
w, h = im.size
px = im.load()

corners = [px[0, 0], px[w - 1, 0], px[0, h - 1], px[w - 1, h - 1]]
cr = sum(c[0] for c in corners) // 4
cg = sum(c[1] for c in corners) // 4
cb = sum(c[2] for c in corners) // 4
TOL = 34


def is_bg(p):
    return abs(p[0] - cr) + abs(p[1] - cg) + abs(p[2] - cb) <= TOL


visited = [[False] * w for _ in range(h)]
queue = deque()
for x in range(w):
    for y in (0, h - 1):
        if is_bg(px[x, y]):
            queue.append((x, y))
            visited[y][x] = True
for y in range(h):
    for x in (0, w - 1):
        if is_bg(px[x, y]):
            queue.append((x, y))
            visited[y][x] = True

while queue:
    x, y = queue.popleft()
    px[x, y] = (px[x, y][0], px[x, y][1], px[x, y][2], 0)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nx, ny = x + dx, y + dy
        if 0 <= nx < w and 0 <= ny < h and not visited[ny][nx] and is_bg(px[nx, ny]):
            visited[ny][nx] = True
            queue.append((nx, ny))

im.save(LOGO)
print("done, saved", LOGO)
