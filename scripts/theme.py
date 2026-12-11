"""Colours shared by every generated SVG.

Taken from the default (Fall '26) look of https://cupid-blog.pages.dev/fall/ :
cobalt / violet / magenta chapter colours, a teal accent, an amber spark and a
periwinkle "hub" blue on a near-black navy panel. The light theme keeps the same
hues but uses the saturated daytime chapter colours as ink on a pale background.
"""

DARK = {
    "bg": "#02062b",       # --fl-panel (light mode value, deep navy)
    "bg2": "#04106a",      # --fl-c1 (night)
    "bg3": "#3b0061",      # --fl-c2 (night)
    "ink": "#ffffff",      # --fl-on
    "muted": "#a9bbff",    # --fl-frag
    "faint": "#6f8af5",    # --fl-hub (night)
    "line": "#7f9bff",     # --fl-hub
    "accent": "#3ff0c4",   # --fl-teal
    "spark": "#ffb35c",    # --fl-spark
    "magenta": "#b2005b",  # --fl-c3
    "violet": "#7000a9",   # --fl-c2
    "cobalt": "#0a22b0",   # --fl-c1
    "card": "#0a1040",
    "border": "#1d2a7a",
}

LIGHT = {
    "bg": "#f5f7ff",
    "bg2": "#e8edff",
    "bg3": "#f3e8ff",
    "ink": "#050a3a",      # --fl-ink
    "muted": "#3a4380",
    "faint": "#7f9bff",
    "line": "#0a22b0",
    "accent": "#00875f",   # teal darkened for contrast on white
    "spark": "#b03400",    # --fl-c4
    "magenta": "#b2005b",
    "violet": "#7000a9",
    "cobalt": "#0a22b0",
    "card": "#ffffff",
    "border": "#d4dbff",
}

SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, system-ui, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
