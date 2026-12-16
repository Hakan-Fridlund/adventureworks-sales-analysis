"""
Module for palette, visualization settings and plot functions.
"""

import seaborn as sns
# import plotly.express as px
# import plotly.io as pio
# import plotly.graph_objects as go
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import matplotlib.dates as mdates
import pandas as pd


# custom okabe_ito optimized for tritanopi, best overall
okabe_ito = ['#009E73','#E69F00','#0072B2','#CC79A7'
                       ,'#56B4E9','#D55E00','#F0E442','#000000']

# old custom order for my okabe_ito palette (for white background) optimized order for greyscale
okabe_ito_old = ['#0072B2','#E69F00','#009E73','#56B4E9','#D55E00','#CC79A7','#F0E442','#000000']

#custom ordered glasbey for 20 colors. optimized for white background, greyscale and color blindness
glasbey_20 = ["#CC0036","#0994D4","#28540C","#600C84","#A20C60","#6660FC","#905038","#049084",
              "#D86C3C", "#0000EA","#9678C0","#593500","#F6548A","#08008A","#978700","#006A9C",
              "#843C84","#D08404","#781E36","#0A8640",]

# makes the palette cyclic for more than 20 colors
glasbey_20 = glasbey_20 * 3


MARKERS = ['o', 's', '^', 'D', 'v', 'P', 'X', '*']
DASHES = ['', (4, 1.5), (3, 1.25, 1.5, 1.25)]  # "" = solid line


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

def plot_category_sales(dataframe: pd.DataFrame,palette: list, start_date: str = None, end_date: str = None) -> None:
    """Plot total sales by product category and shows period if argument is given"""

    n_categories = dataframe['Category'].nunique()

    fig, ax = plt.subplots()
    bars = ax.bar(dataframe['Category'], dataframe['SalesAmount'], color=palette[:n_categories])

    ax.bar_label(bars, fmt=lambda v: f"{v / 1_000_000:.1f} M", padding=4)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v / 1_000_000:.0f} M"))

    ax.set_title("Sales by Product Category")

    if start_date is not None and end_date is not None:
        display_end_date = pd.to_datetime(end_date) - pd.Timedelta(days=1)
        ax.set_title(f"Sales by Product Category\n{start_date} – {display_end_date:%Y-%m-%d}")

    ax.set_xlabel("Product Category")
    ax.set_ylabel("Sales Amount (Millions)")

    plt.tight_layout()
    plt.show()


def plot_monthly_sales(dataframe: pd.DataFrame, palette: list) -> None:
    """Plot total sales per calendar month."""

    plot_data = dataframe.assign(Month=pd.to_datetime(dataframe[['OrderYear', 'OrderMonth']]
            .rename(columns={'OrderYear': 'year', 'OrderMonth': 'month'}).assign(day=1)))

    fig, ax = plt.subplots()
    sns.lineplot(data=plot_data, x='Month', y='SalesAmount', marker='o', color=palette[7], ax=ax)

    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v / 1_000_000:.1f} M"))
    fig.autofmt_xdate(rotation=45)

    ax.set_title("Monthly Sales")
    ax.set_xlabel("Month (YYYY-MM)")
    ax.set_ylabel("Sales Amount")

    plt.tight_layout()
    plt.show()


def plot_monthly_sales_by_year(dataframe: pd.DataFrame, palette: list) -> None:
    """Compare monthly sales across years."""

    n_years = dataframe['OrderYear'].nunique()

    fig, ax = plt.subplots()
    sns.lineplot(data=dataframe.assign(Year=dataframe['OrderYear'].astype(str)),
                 x='OrderMonth', y='SalesAmount', hue='Year', palette=palette[:n_years],
                 markers=MARKERS[:n_years],dashes=False, style='Year', ax=ax)

    ax.set_xticks(range(1, 13))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v / 1_000_000:.1f} M"))

    ax.set_title("Monthly Sales by Year")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales Amount")

    plt.tight_layout()
    plt.show()


def plot_region_sales(dataframe: pd.DataFrame, palette: list) -> None:
    """Plot total sales by region."""

    n_regions = dataframe['Region'].nunique()

    fig, ax = plt.subplots()
    bars = ax.bar(dataframe['Region'],dataframe['SalesAmount'],color=palette[:n_regions])

    ax.bar_label(bars, fmt=lambda v: f"{v / 1_000_000:.1f} M", padding=4)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v / 1_000_000:.0f} M"))

    ax.set_title("Sales by Region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Sales Amount (Millions)")

    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()
    plt.show()