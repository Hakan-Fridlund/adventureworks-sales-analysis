"""
Module for palette and visualization settings,
"""

import seaborn as sns
# import plotly.express as px
# import plotly.io as pio
# import plotly.graph_objects as go
import matplotlib.pyplot as plt


# custom okabe_ito optimized for tritanopi, best overall
okabe_ito = ['#009E73','#E69F00','#0072B2','#CC79A7'
                       ,'#56B4E9','#D55E00','#F0E442','#000000']

# old custom order for my okabe_ito palette (for white background) optimized order for greyscale
okabe_ito_old = ['#0072B2','#E69F00','#009E73','#56B4E9','#D55E00','#CC79A7','#F0E442','#000000']

#custom ordered glasbey for 20 colors. optimized for white background, greyscale and color blindness
glasbey_20 = ["#CC0036","#0994D4","#28540C","#600C84","#A20C60","#6660FC","#905038","#049084",
              "#D86C3C", "#0000EA","#9678C0","#593500","#F6548A","#08008A","#978700","#006A9C",
              "#843C84","#D08404","#781E36","#0A8640",]

# makes the palette cyclic for more than 20 colors, max is now 60
glasbey_20 = glasbey_20 * 3


MARKERS = ["o", "s", "^", "D", "v", "P", "X", "*"]
DASHES = ["", (4, 1.5), (3, 1.25, 1.5, 1.25)]  # "" = solid line


PALETTES: dict[str, list[str]] = {'okabe_ito': okabe_ito,
    'okabe_ito_old': okabe_ito_old, 
    'glasbey_20': glasbey_20,}

# To set histogram figsizes, recommended on histplots for better bellshapes
HIST_FIGSIZE = (6.5, 5.5)

#====Global settings ========IMPORTANT========================================================================
# SEABORN - For these diagram types (see below) saturation needs to be manually set to 1 (since standard=0.75)
# sns.barplot() /sns.countplot() / sns.boxplot() / sns.violinplot()	/ sns.boxenplot()
#=============================================================================================================
sns.set_theme(style='whitegrid', font='DejaVu Sans')

plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 11

plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.titleweight'] = 'bold'
plt.rcParams['axes.labelsize'] = 11

plt.rcParams['xtick.labelsize'] = 10
plt.rcParams['ytick.labelsize'] = 10

plt.rcParams['legend.fontsize'] = 10
plt.rcParams['legend.title_fontsize'] = 11
plt.rcParams['legend.frameon'] = False
plt.rcParams['legend.loc'] = 'best'
plt.rcParams['legend.borderaxespad'] = 0.8

plt.rcParams['axes.linewidth'] = 0.8
plt.rcParams['axes.spines.top'] = False
plt.rcParams['axes.spines.right'] = False

plt.rcParams['lines.linewidth'] = 1.8
plt.rcParams['lines.markersize'] = 6

plt.rcParams['xtick.major.width'] = 0.8
plt.rcParams['ytick.major.width'] = 0.8
plt.rcParams['xtick.major.size'] = 4
plt.rcParams['ytick.major.size'] = 4

plt.rcParams['axes.grid'] = True
plt.rcParams['axes.grid.axis'] = 'y'
plt.rcParams['axes.axisbelow'] = True

plt.rcParams['grid.color'] = '#D9D9D9'
plt.rcParams['grid.alpha'] = 0.6
plt.rcParams['grid.linewidth'] = 0.7
plt.rcParams['grid.linestyle'] = '-'

plt.rcParams['figure.figsize'] = (9, 5.5)
plt.rcParams['figure.dpi'] = 120

plt.rcParams['savefig.dpi'] = 300
plt.rcParams['savefig.bbox'] = 'tight'
plt.rcParams['savefig.facecolor'] = 'white'


# ===== Plotly: global settings ==================
# PLOTLY_WIDTH = 1200
# PLOTLY_HEIGHT = 750
# PLOTLY_FONT = "DejaVu Sans, Verdana, Arial, sans-serif"

# px.defaults.width = PLOTLY_WIDTH
# px.defaults.height = PLOTLY_HEIGHT

# pio.templates["project"] = go.layout.Template(layout=dict(
#     font=dict(family=PLOTLY_FONT, size=11, color="#222222"),
#     title=dict(font=dict(size=16, weight="bold"), x=0.5),
#     paper_bgcolor="white", plot_bgcolor="white",
#     margin=dict(t=70, l=60, r=60, b=55),
#     xaxis=dict(title=dict(font=dict(size=11)), tickfont=dict(size=10)),
#     yaxis=dict(title=dict(font=dict(size=11)), tickfont=dict(size=10)),
#     legend=dict(font=dict(size=10), title=dict(font=dict(size=11)))))

# pio.templates.default = "simple_white+project"
