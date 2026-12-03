import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, re, ast

fig = plt.figure(figsize=(12.5, 9.5))
ax = fig.add_subplot(111)
records = []
def box(x, y, w, h, text, fc):
    ax.add_patch(plt.Rectangle((x, y), w, h, facecolor=fc, edgecolor='#333', lw=0.8, zorder=2))
    t = ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=8.2, zorder=3, linespacing=1.35)
    records.append(((x, y, w, h), t, text))

src = open('benchmark_figures.py').read()
# capture only the workflow_results figure section (from its fig creation to its savefig)
wf = src[src.index('# --- workflow_results.png'):] if '# --- workflow_results.png' in src else src
calls = re.findall(r"^box\((.*)\)\s*$", wf, re.M)
n = 0
for c in calls:
    parts = ast.literal_eval('(' + c + ')')
    box(*parts); n += 1
ax.set_xlim(0, 10.3); ax.set_ylim(0, 11)
fig.canvas.draw()
inv = ax.transData.inverted()
bad = 0
for (x, y, w, h), t, text in records:
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    (x0, y0) = inv.transform((bb.x0, bb.y0)); (x1, y1) = inv.transform((bb.x1, bb.y1))
    ov = []
    if y0 < y - 0.02: ov.append(f'bottom {y-y0:.2f}')
    if y1 > y + h + 0.02: ov.append(f'top {y1-(y+h):.2f}')
    if x0 < x - 0.02: ov.append(f'left {x-x0:.2f}')
    if x1 > x + w + 0.02: ov.append(f'right {x1-(x+w):.2f}')
    if ov: bad += 1
    print(f"{text.splitlines()[0][:42]:44s} {'OVERFLOW ' + ','.join(ov) if ov else 'fits'}")
print(f'boxes: {n} | overflowing: {bad}')
