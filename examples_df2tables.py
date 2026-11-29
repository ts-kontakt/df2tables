import random
from datetime import datetime, timedelta
from pathlib import Path

import df2tables as df2t


def get_output_path(filename):
    """Return a Path for the output file, saving to home dir if no directory component is given."""
    filepath = Path(filename)
    if filepath.parent != Path("."):
        filepath.parent.mkdir(parents=True, exist_ok=True)
    else:
        filepath = Path.home() / filepath
    return filepath


def create_random_dataframe(num_rows=100):
    """Generate a diverse random DataFrame with HTML color-coded cells."""
    import matplotlib
    import matplotlib.colors as mcolors
    import numpy as np
    import pandas as pd

    def get_color_gradient(num_colors=100):
        """Generate YlGnBu gradient color codes with contrasting text."""
        cmap = matplotlib.colormaps["YlGnBu"]
        color_indices = np.linspace(0, 1, num_colors)
        colors = []
        half = len(color_indices) / 2
        for cnt, i in enumerate(color_indices):
            rgba_color = cmap(i)
            hex_color = mcolors.rgb2hex(rgba_color[:3])
            text_style = "color:white;" if cnt > half else ""
            colors.append(
                f"<code style='width:100%;{text_style}background-color:{hex_color}'>{hex_color}</code>"
            )
        return colors

    priority_levels = ["Low priority", "Medium priority", "High priority", "Emergency"]
    credit_ratings = ["Excellent", "Good", "Average", "Fair", "Poor"]

    def generate_random_date(min_year=1990, max_year=datetime.now().year):
        """Generate a random date between min_year and max_year."""
        start = datetime(min_year, 1, 1, 0, 0, 0)
        years = max_year - min_year + 1
        end = start + timedelta(days=365 * years)
        return (start + (end - start) * random.random()).date()

    lorem_ipsum_text = """
    Lorem ipsum dolor sit amet, consectetur adipiscing elit. Duis at ipsum ut ex venenatis tempor. Cras fermentum metus nec massa viverra cursus. Integer pretium massa non mauris tincidunt, at porttitor massa pretium. Nulla vel felis justo. Pellentesque vel eros nec metus varius laoreet. Mauris accumsan ornare pellentesque. Maecenas gravida urna mollis gravida iaculis. Aenean a nunc vel sapien tempor scelerisque. Donec vitae hendrerit enim.
    Integer in aliquet urna, sit amet vestibulum ante. Aliquam vitae convallis ante. Donec ut arcu et lacus condimentum maximus eget quis nunc. Sed eu ornare justo. Suspendisse ligula tellus, condimentum quis vulputate quis, ornare id enim. Pellentesque at ante mattis felis pulvinar aliquet ut at urna. Nunc a libero ac sem posuere tempor eget et nisi. Maecenas nunc purus, consequat eu faucibus at, volutpat vitae nunc. Pellentesque quis odio magna. Mauris suscipit a tortor et volutpat. Nam id ex quis ligula ultricies iaculis vitae sit amet nisl. Curabitur et mauris vel sem congue imperdiet sed sit amet orci.
    """
    words = [
        x for x in set(map(lambda x: x.strip(), lorem_ipsum_text.split(" ")))
        if len(x) > 3
    ]

    result = []
    colors = get_color_gradient(num_rows)
    for i in range(num_rows):
        row = [
            str(generate_random_date()),
            random.choice(priority_levels),
            random.randint(100, 100000),
            random.uniform(-10, 10),
            random.uniform(-1, 1),
            random.choice(credit_ratings),
            repr(random.choice([True, False])),
            colors[i],
        ]
        result.append(row)

    columns = [f"col{i}" for i in range(len(result[0]))]
    return pd.DataFrame(result, columns=columns)


def create_random_dataframe2(num_rows=100):
    """Generate a synthetic DataFrame with dates, text, numeric and categorical columns."""
    import pandas as pd

    healthcare_priorities = [
        "Low priority",
        "Medium priority",
        "High priority",
        "Emergency",
    ]
    credit_ratings = ["Excellent", "Good", "Average", "Fair", "Poor"]
    lorem_ipsum_words = [
        word.strip()
        for word in """
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Duis at ipsum ut ex venenatis tempor.
        Cras fermentum metus nec massa viverra cursus. Integer pretium massa non mauris tincidunt,
        at porttitor massa pretium.
        """.split()
        if len(word.strip()) > 3
    ]

    def get_random_date(min_year=1990):
        """Generate a random date between min_year and the current year."""
        current_year = datetime.now().year
        start = datetime(min_year, 1, 1)
        end = datetime(current_year, 12, 31)
        delta = end - start
        random_days = random.randint(0, delta.days)
        return (start + timedelta(days=random_days)).date()

    data = []
    for _ in range(num_rows):
        row = [
            str(get_random_date()),
            random.choice(lorem_ipsum_words),
            random.randint(100, 100_000),
            random.uniform(-10, 10),
            random.uniform(-1, 1),
            random.choice(healthcare_priorities),
            random.choice(credit_ratings),
            str(random.choice([True, False])),
        ]
        data.append(row)

    columns = [
        "date",
        "description",
        "quantity",
        "change",
        "percentage",
        "priority",
        "rating",
        "is_active",
    ]
    return pd.DataFrame(data, columns=columns)


def create_complex_polars_dataframe(num_rows=200):
    """Generate a Polars DataFrame with diverse column types for demonstration."""
    try:
        import polars as pl
    except ImportError:
        print("Warning: polars is not installed. Install with: pip install polars")
        return None

    base_date = datetime(2024, 1, 1)

    return pl.DataFrame(
        {
            "name": [f"user_{i}" for i in range(num_rows)],
            "age": [random.randint(18, 80) for _ in range(num_rows)],
            "score": [str(round(random.uniform(0, 10000), 2)) for _ in range(num_rows)],
            "active": [random.choice([True, False]) for _ in range(num_rows)],
            "category": [random.choice(["A", "B", "C", None]) for _ in range(num_rows)],
            "timestamp": [
                base_date + timedelta(days=random.randint(0, 365))
                for _ in range(num_rows)
            ],
            "value": [random.gauss(0, 1) for _ in range(num_rows)],
            "metadata": [
                {"key": i, "value": random.random()} if random.random() > 0.2 else None
                for i in range(num_rows)
            ],
            "duration": [
                # real timedelta values -> polars Duration dtype (pl.duration()
                # expressions here would end up as opaque Object cells)
                timedelta(seconds=random.randint(0, 3600))
                for _ in range(num_rows)
            ],
        }
    )


def render_random_table(num_rows: int = 10_000, cfg=None, theme=None):
    """Render a random DataFrame to an HTML table file.

    Args:
        num_rows: Number of rows to generate. Higher values produce larger files
                   and longer render times. Above ~50k rows consider using
                   startfile=False.
        cfg: extra DataTables options merged into the table (js_opts).
        theme: optional table theme, one of ``df2t.THEMES`` -
                   ``"condensed"`` (dense table, everything in the condensed
                   face, zebra) or ``"narrow"`` (booktabs-like: text in Inter
                   Tight, headers and numbers condensed). ``None`` is the
                   standard look. The output file name carries the theme name,
                   so the renderings can be compared side by side.
    """
    if cfg is None:
        cfg = {}

    df = create_random_dataframe(num_rows=num_rows)
    suffix = f"_{theme}" if theme else ""
    outfile = get_output_path(f"rnd_table2{suffix}.html")
    df2t.render(
        df,
        to_file=str(outfile),
        precision=3,
        title=f"Example Diverse Random Data {num_rows:,d} rows!".replace(",", " "),
        format_negatives=True,
        render_opts={"table_theme": theme} if theme else None,
        js_opts=cfg,
    )
    print(f"Saved to: {outfile}")


def render_installed_packages():
    """Render the list of installed Python packages to an HTML table file."""
    import pandas as pd

    def get_installed_packages():
        """Return a DataFrame of installed packages, falling back to random data on error."""
        try:
            from importlib.metadata import distributions

            rows = [
                (dist.metadata["Name"], dist.version, str(dist.locate_file("")))
                for dist in sorted(
                    distributions(), key=lambda d: d.metadata["Name"].lower()
                )
            ]
            return pd.DataFrame(rows, columns=["name", "version", "path"])
        except Exception as e:
            print(f"Could not read installed packages ({e}) - using random data")
            return create_random_dataframe(num_rows=100)

    outfile = get_output_path("pkg_table.html")
    df2t.render(get_installed_packages(), to_file=str(outfile))
    print(f"Saved to: {outfile}")


def render_stock_prices(primary_ticker="SPY", alternative_ticker="GLD", 
    years_back=10, theme="narrow"):
    """Fetch and render historical daily closing prices for two tickers.

    Requires: pip install yfinance
    """
    from datetime import date

    try:
        import yfinance as yf
    except ImportError:
        print("yfinance is not installed. Install with: pip install yfinance")
        return

    tickers = [alternative_ticker, primary_ticker]
    end_date = date.today()
    start_date = end_date - timedelta(days=years_back * 365)
    price_data = yf.download(tickers, start=start_date, end=end_date)

    outfile = get_output_path("price_data.html")
    
    df2t.render(price_data.reset_index(),
    render_opts={"table_theme": theme},
    to_file=str(outfile), title="Price data")
    print(f"Saved to: {outfile}")


def render_polars_dataframe(num_rows=100, cfg=None):
    """Create and render a Polars DataFrame to an HTML table file.

    Requires: pip install polars
    """
    if cfg is None:
        cfg = {}
    polars_df = create_complex_polars_dataframe(num_rows)
    if polars_df is None:
        return

    outfile = get_output_path("polars_table.html")
    cfg = {**(cfg or {}), "fixedColumns": {"start": 1}}
    df2t.render(
        polars_df,
        to_file=str(outfile),
        format_negatives=True,
        title=f"Complex Polars DataFrame - {num_rows:,d} rows <br> <i>(Scroll right to see fixed column on left)</i>",
        js_opts=cfg,
    )
    print(f"Saved to: {outfile}")


# Example configuration for render_polars_dataframe.
# Bad/non-existent keys are intentionally included to demonstrate that
# df2tables safely ignores unknown options rather than crashing.
config = {
    "missing": {"missing": None},  # intentionally unknown key — safely ignored
    "none_existent": True,         # intentionally unknown key — safely ignored
    "layout": {
        "top2end": "pageLength",
        "top1end": "info",
        "topend": "search",
    },
    'locale_fmt': True, 
    
    
    "language": {
        "searchPlaceholder": "Search in all text columns"
    },
    "caption": "Custom options passed to table",
    # "scrollCollqapse": True,
    "scrollCollapse": False,
    "scrollY": False,
    "scrollX": False,
}

if __name__ == "__main__":
    tdf = create_random_dataframe2()
    # Large dataset example (uncomment to run):
    # render_random_table(500_000, cfg=config)

    render_polars_dataframe(300, config)
    render_installed_packages()
    render_random_table(10_000)
    # The same data with the opt-in table themes
    # (render_opts={"table_theme": <name>}), written next to the default file:
    #   condensed - dense "trading table": everything in IBM Plex Sans
    #               Condensed 12px, zebra, per-column separators
    #   narrow    - booktabs-like "Kimi" typography: text in Inter Tight,
    #               headers and numbers in the condensed face, rules only
    for theme_name in df2t.THEMES:
        render_random_table(10_000, theme=theme_name)
    render_stock_prices("SPY", "GLD", theme="condensed") 
