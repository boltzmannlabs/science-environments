# Programmatic overflow check: re-execute figure code with instrumented box(); compare each
# text's rendered bbox (in data coords) against its rectangle. No vision needed.
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, runpy, sys, io

fig = plt.figure(figsize=(12.5, 9.5))
ax = fig.add_subplot(111)
plt.rcParams['font.size'] = 9

rects = []
orig_box = None
# load script source and exec with instrumented box
src = open('benchmark_figures.py').read()
# strip its own figure creation
import re
src = src.split("fig = plt.figure", 1)[1]
src = "fig = plt.figure" + src
ns = {'__name__': 'check'}
exec(compile(src, 'benchmark_figures.py', 'exec'), ns)
box_fn = ns['box']
# box_fn already ran; instead re-do: monkeypatch happened too late. Simpler: patch plt.Rectangle to record.
