# Direct: patch box() BEFORE exec by pre-defining it in the namespace
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

fig = plt.figure(figsize=(12.5, 9.5))
ax = fig.add_subplot(111)

records = []
def box(x, y, w, h, text, fc):
    ax.add_patch(plt.Rectangle((x, y), w, h, facecolor=fc, edgecolor='#333', lw=0.8, zorder=2))
    t = ax.text(x + w / 2, y + h / 2, text, ha='center', va='center', fontsize=8.2, zorder=3, linespacing=1.35)
    records.append(((x, y, w, h), t, text))
def arrow(x1, y1, x2, y2, style='-|>', color='#444'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle=style, color=color, lw=1.1), zorder=1)

src = open('benchmark_figures.py').read()
idx = src.index('def box')
tail = src[src.index('# Lane titles'):] if '# Lane titles' in src else src
ns = {'__name__':'chk','plt':plt,'ax':ax,'fig':fig,'box':box,'arrow':arrow,'os':__import__('os')}
body = src[src.index('fig = plt.figure'):]
# remove original defs of box/arrow and figure creation from body
body = body.replace("def box(x, y, w, h, text, fc):\n    ax.add_patch(plt.Rectangle((x, y), w, h, facecolor=fc, edgecolor='#333', lw=0.8, zorder=2))\n    ax.text(x + w / 2, y + h / 2, text, ha='center', va='center', fontsize=8.2, zorder=3, linespacing=1.35)\n",'')
body = body.replace("def arrow(x1, y1, x2, y2, style='-|>', color='#444'):\n    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),\n                arrowprops=dict(arrowstyle=style, color=color, lw=1.1), zorder=1)\n",'')
body = body.split('fig = plt.figure',1)[1]
body = 'fig = plt.figure' + body
# neutralize savefig to avoid overwriting good PNGs during check
body = body.replace("fig.savefig(f'{FIG}/workflow_results.png', dpi=150)", "pass")
body = body.replace("fig.savefig(f'{FIG}/results_comparison.png', dpi=150)", "pass")
try:
    exec(compile(body, 'figcode', 'exec'), ns)
except SystemExit:
    pass
fig.canvas.draw()
inv = ax.transData.inverted()
bad = 0
for (x,y,w,h), t, text in records:
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    (x0,y0) = inv.transform((bb.x0, bb.y0)); (x1,y1) = inv.transform((bb.x1, bb.y1))
    overflow = []
    if y0 < y - 0.02: overflow.append(f'bottom {y-y0:.3f}')
    if y1 > y + h + 0.02: overflow.append(f'top {y1-(y+h):.3f}')
    if x0 < x - 0.02: overflow.append(f'left {x-x0:.3f}')
    if x1 > x + w + 0.02: overflow.append(f'right {x1-(x+w):.3f}')
    tag = text.split(chr(10))[0][:38]
    status = 'OVERFLOW: ' + ','.join(overflow) if overflow else 'fits'
    if overflow: bad += 1
    print(f'{tag:40s} {status}')
print('boxes checked:', len(records), '| overflowing:', bad)
