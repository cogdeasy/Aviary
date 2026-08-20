"""
Rolls-Royce visual identity used by the Aviary user interfaces.

Colors, fonts and asset paths gathered in one place so the dashboard, the
graphical mission designer and the generated plots/reports share a single
palette.
"""

from pathlib import Path

# Rolls-Royce palette
RR_BLUE = '#10069F'
RR_BLUE_DARK = '#0B0470'
RR_BLUE_LIGHT = '#4C43C4'
RR_WHITE = '#FFFFFF'
RR_BLACK = '#111111'
RR_GREY = '#F2F2F4'
RR_BORDER = '#E5E5EA'
RR_ACCENT = '#7A8CFF'
RR_MAGENTA = '#8E1B8E'
RR_TEAL = '#00857D'

#: Series colors used for plots with more than one line.
RR_PALETTE = (
    RR_BLUE,
    RR_TEAL,
    RR_MAGENTA,
    RR_BLUE_LIGHT,
    '#C8102E',
    '#5A5A5A',
    '#0091DA',
    '#B58500',
    RR_BLUE_DARK,
    '#00594F',
)

RR_FONT = "Inter, Montserrat, 'Helvetica Neue', Helvetica, Arial, sans-serif"

PRODUCT_NAME = 'Rolls-Royce Aviary'

ASSETS_DIR = Path(__file__).parent.parent / 'visualization' / 'assets'
LOGO_FILE = ASSETS_DIR / 'rolls-royce-logo.png'
LIVERY_FILE = ASSETS_DIR / 'rolls_royce_livery.png'


def report_banner():
    """Markdown banner placed at the top of generated reports."""
    return f'<span style="color:{RR_BLUE};font-weight:700">{PRODUCT_NAME}</span>'


def cli_banner():
    """Single line banner printed by the command line tools."""
    return (
        '============================================\n'
        f' {PRODUCT_NAME.upper()}\n'
        ' Aircraft design, analysis and optimisation\n'
        '============================================'
    )


def apply_matplotlib_theme():
    """Apply the Rolls-Royce palette to matplotlib figures created afterwards."""
    import matplotlib as mpl
    from cycler import cycler

    mpl.rcParams.update(
        {
            'axes.prop_cycle': cycler(color=list(RR_PALETTE)),
            'axes.edgecolor': RR_BORDER,
            'axes.labelcolor': RR_BLACK,
            'axes.titlecolor': RR_BLUE,
            'axes.titleweight': 'bold',
            'figure.facecolor': RR_WHITE,
            'axes.facecolor': RR_WHITE,
            'grid.color': RR_BORDER,
            'text.color': RR_BLACK,
            'xtick.color': RR_BLACK,
            'ytick.color': RR_BLACK,
            'legend.frameon': False,
        }
    )


def style_bokeh_figure(fig):
    """Apply the Rolls-Royce palette to a Bokeh figure."""
    fig.background_fill_color = RR_WHITE
    fig.border_fill_color = RR_WHITE
    fig.outline_line_color = RR_BORDER
    fig.grid.grid_line_color = RR_BORDER
    fig.title.text_color = RR_BLUE
    fig.xaxis.axis_label_text_color = RR_BLACK
    fig.yaxis.axis_label_text_color = RR_BLACK
    return fig
