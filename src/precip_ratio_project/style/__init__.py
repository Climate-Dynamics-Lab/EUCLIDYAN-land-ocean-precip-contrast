from importlib.resources import files
import matplotlib.pyplot as plt

from .constants import CONDITION_COLORS, CONDITION_LINESTYLES, CONDITION_LEGEND_LABELS, VARIABLES, axis_label, get

_STYLE_FILE = files(__package__) / "figure_style.mplstyle"

def use_paper_style():
    """Apply the publication style globally for this session."""
    plt.style.use(str(_STYLE_FILE))