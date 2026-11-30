CONDITION_COLORS = {
    "era5": "#D55E00",
    "cmip6_hist": "#0072B2",   # Okabe–Ito: colorblind-safe
    "gpcp": "#E69F00",
    "imerg": "#CC79A7",
    "unicolor": "#000000",
}

CONDITION_LINESTYLES = {
    "era5": "--",
    "cmip6_hist": "-",  
    "gpcp": ":",
}

CONDITION_LEGEND_LABELS = {
    "era5": "ERA5",
    "cmip6_hist": "CMIP6 hist",  
    "gpcp": "GPCP",
    "imerg": "IMERG",
}

VARIABLES = {
    "precip":  {"label": "Precipitation", "unit": "mm\,day$^{-1}$", "lim": None},
    "precip_short":  {"label": "$P$", "unit": "mm\,day$^{-1}$", "lim": None},
    "lat":  {"label": "Latitude", "unit": "°N", "lim": None},
    "precip_ratio":  {"label": "Precipitation ratio", "unit": None, "lim": (0,10)},
    "precip_ratio_short":  {"label": "$\chi$", "unit": None, "lim": (0,10)}
}

def axis_label(var: str) -> str:
    v = get(VARIABLES, var)
    return f"{v['label']} / {v['unit']}" if v["unit"] else v["label"]

def get(mapping: dict, key: str):
    """Look up a key with a useful error instead of a bare KeyError."""
    try:
        return mapping[key]
    except KeyError:
        raise KeyError(f"'{key}' not defined. Options: {sorted(mapping)}") from None