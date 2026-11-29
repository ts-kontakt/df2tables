import random
from datetime import datetime, timedelta

import pandas as pd
from flask import Flask, render_template_string, request

import df2tables

# Every theme shipped by the library (df2tables.THEMES, today: condensed and
# narrow). ?theme=<name> in the page URL switches every table on the page to
# it - one render_opts key per table; "default" is the built-in look.
THEMES = ["default", *df2tables.THEMES]

PAGE_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>df2tables - Multiple Tables Demo</title>

    <!-- jQuery + jQuery UI drive the tabs widget only. The DataTables
         assets are NOT hardcoded here: the table 1 fragment brings them
         via render_inline(..., add_scripts=True), so the versions always
         match the df2tables template. -->
    <script src="https://code.jquery.com/jquery-3.7.0.min.js"></script>
    <link rel="stylesheet" href="https://code.jquery.com/ui/1.14.2/themes/base/jquery-ui.min.css">
    <script src="https://code.jquery.com/ui/1.14.2/jquery-ui.min.js"></script>

    <style>
        body {
            font-family: Arial, sans-serif;
            padding: 2em;
            background-color: #f4f4f4;
        }
        #tabs {
            border-radius: 8px;
        }
        .fit-content-wrapper {
            width: fit-content;
            border: 1px solid #ddd;
            padding: 1em;
            margin-top: 1em;
            background-color: #fff;
            border-radius: 8px;
        }
        table.dataTable td span {
            float: right;
        }
        table.dataTable td {
            white-space: nowrap;
            font-size: 0.875rem;
        }
        .tab-description {
            background-color: #f9f9f9;
            border-left: 3px solid rgb(13 110 253 / 43%);
            padding: 1em;
            margin-bottom: 1.5em;
            border-radius: 3px;
        }
        .feature-list {
            margin: 0.5em 0;
            padding-left: 1.5em;
        }
        .feature-list li {
            margin: 0.3em 0;
        }
        /* the demo's own theme switch - plain links: the theme is a server-side
           render option, not a client-side class swap */
        .theme-switch {
            display: flex;
            align-items: center;
            flex-wrap: wrap;
            gap: 0.6em;
            margin: 0 0 1.2em;
            font-size: 0.9rem;
        }
        .theme-switch .label { color: #666; }
        .theme-switch a {
            padding: 0.25em 0.9em;
            border: 1px solid #ccc;
            border-radius: 999px;
            text-decoration: none;
            color: #0a2540;
            background: #fff;
        }
        .theme-switch a.active {
            background: #0a2540;
            border-color: #0a2540;
            color: #fff;
            font-weight: 600;
        }
    </style>

    <script>
        // Initialise the jQuery UI tabs with the page's jQuery. A table
        // fragment with add_scripts=True carries only the DataTables assets
        // (the df2tables template is jQuery-free), so this jQuery and the
        // jQuery UI tabs stay untouched.
        (function($) {
            $(function() {
                $("#tabs").tabs();
            });
        })(jQuery);
    </script>
</head>
<body>

    <h1>df2tables: Multiple DataFrame Rendering Demo</h1>
    <p>Explore different configurations and styling options for rendering pandas DataFrames as interactive DataTables.</p>

    <div class="theme-switch">
        <span class="label">Table theme:</span>
        {% for name in themes %}
        <a href="?theme={{ name }}" class="{{ 'active' if theme == name else '' }}">{{ name|capitalize }}</a>
        {% endfor %}
        <span class="label">
            &mdash; one option for every table on this page:
            <code>render_opts={"table_theme": "&lt;name&gt;"}</code>
            (a theme is a CSS layer: it never changes the data, the search or the export)
        </span>
    </div>

    <div id="tabs">
        <ul>
            <li><a href="#tabs-1">Basic Display</a></li>
            <li><a href="#tabs-2">Custom Layout</a></li>
            <li><a href="#tabs-3">Scrollable + Fixed Column</a></li>
            <li><a href="#tabs-4">Self-Contained Inline</a></li>
        </ul>

        <div id="tabs-1">
            <div class="tab-description">
                <h3>Basic Display with Column Reorder</h3>
                <p>Mixed-type dataset (dates, categories, numbers) with the standard DataTables look:
                striped rows, hover highlight, and draggable column headers.
                Negative values are coloured red.</p>
                <ul class="feature-list">
                    <li><strong>Dataset:</strong> synthetic records - date, description, quantity, change, percentage, priority, rating, is_active</li>
                    <li><strong>CSS class:</strong> <code>display</code> - stripe, hover, order-column, row-border</li>
                    <li><strong>Column reorder:</strong> enabled - drag any header left or right to rearrange columns</li>
                    <li><strong>Negative formatting:</strong> enabled - negative values rendered in red</li>
                </ul>
            </div>
            <div class="">
                {{ table1_html | safe }}
            </div>
        </div>

        <div id="tabs-2">
            <div class="tab-description">
                <h3>Custom Layout with Numeric Formatting</h3>
                <p>Sales dataset with a reorganised control bar and compact styling;
                numeric columns rendered with 4-decimal precision.</p>
                <ul class="feature-list">
                    <li><strong>Dataset:</strong> sales records - date, region, product, units, unit_price, revenue, margin</li>
                    <li><strong>CSS class:</strong> <code>display compact hover</code> - reduced row padding, hover highlight</li>
                    <li><strong>Numeric formatting:</strong> <code>revenue</code> and <code>margin</code> - 4 decimal places, negatives in red</li>
                    <li><strong>Page length:</strong> 25 rows</li>
                    <li><strong>Custom layout:</strong> info top-left, page-length selector below, search top-right</li>
                    <li><strong>Column control:</strong> enabled</li>
                    <li><strong>Wrapper:</strong> <code>fit-content</code></li>
                </ul>
            </div>
            <div class="fit-content-wrapper">
                {{ table2_html | safe }}
            </div>
        </div>

        <div id="tabs-3">
            <div class="tab-description">
                <h3>Scrollable View with Fixed Column</h3>
                <p>Wide products x months matrix (25 columns); vertical and horizontal scrolling
                replace pagination and the leftmost column stays pinned while the rest scrolls freely.</p>
                <ul class="feature-list">
                    <li><strong>Dataset:</strong> 25-column SKU x month matrix (product + 24 monthly values)</li>
                    <li><strong>Fixed columns:</strong> 1 column pinned left - the product name stays visible while scrolling right</li>
                    <li><strong>Scroll area:</strong> <code>scrollY: 60vh</code> vertical, <code>scrollX: 50vw</code> horizontal</li>
                    <li><strong>Scroll collapse:</strong> enabled - viewport shrinks when rows are fewer than the scroll height</li>
                    <li><strong>Pagination:</strong> disabled - all rows in one scrollable block</li>
                    <li><strong>Column control:</strong> disabled</li>
                    <li><strong>CSS class:</strong> <code>display</code></li>
                    <li><strong>Custom placeholder:</strong> search input text overridden via <code>language.searchPlaceholder</code></li>
                </ul>
            </div>
            <div>
                {{ table3_html | safe }}
            </div>
        </div>

        <div id="tabs-4">
            <div class="tab-description">
                <h3>Self-Contained Inline Table</h3>
                <p>Rendered with <code>render_inline(..., add_scripts=True)</code>: the table
                brings its own <code>&lt;link&gt;</code> and <code>&lt;script&gt;</code> tags
                (DataTables assets from the CDN), so the fragment is fully self-sufficient -
                it would work even without the assets carried by the table 1 fragment.</p>
                <ul class="feature-list">
                    <li><strong>Dataset:</strong> small contacts list with clickable <code>mailto:</code> links rendered as HTML</li>
                    <li><strong>add_scripts=True:</strong> CSS/JS dependencies included automatically with the table</li>
                    <li><strong>Dropdown filters:</strong> low-cardinality columns (role, city) get search-list dropdowns</li>
                    <li><strong>Page length:</strong> 5 rows</li>
                    <li><strong>CSS class:</strong> <code>display compact</code></li>
                </ul>
            </div>
            {{ table4_html | safe }}
        </div>
    </div>

</body>
</html>
"""


def generate_random_dataframe(num_rows=100):
    """Generate a synthetic DataFrame with mixed column types."""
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


def generate_financial_dataframe(num_rows=120):
    """Generate a synthetic sales DataFrame: dates, regions, products, money values."""
    regions = ["North", "South", "East", "West", "Central"]
    products = ["Widget", "Gadget", "Gizmo", "Doodad", "Thingamabob"]
    start = datetime(2023, 1, 1)

    data = []
    for _ in range(num_rows):
        units = random.randint(1, 50)
        unit_price = round(random.uniform(5, 500), 2)
        data.append([
            (start + timedelta(days=random.randint(0, 730))).strftime("%Y-%m-%d"),
            random.choice(regions),
            random.choice(products),
            units,
            unit_price,
            round(units * unit_price, 2),
            round(random.uniform(-0.25, 0.6), 4),
        ])

    return pd.DataFrame(
        data,
        columns=["date", "region", "product", "units", "unit_price", "revenue", "margin"],
    )


def generate_wide_dataframe(num_rows=60, num_months=24):
    """Generate a wide products x months matrix for scroll demonstrations."""
    products = [f"SKU-{i:03d}" for i in range(1, num_rows + 1)]
    data = {"product": products}
    for month in range(1, num_months + 1):
        data[f"m{month:02d}"] = [
            round(random.gauss(1000, 300), 2) for _ in range(num_rows)
        ]
    return pd.DataFrame(data)


def generate_contacts_dataframe(num_rows=8):
    """Generate a small contacts list with HTML mailto links (self-contained demo)."""
    first_names = ["Ada", "Alan", "Grace", "Edsger", "Barbara", "Donald", "Margaret", "Dennis"]
    last_names = ["Lovelace", "Turing", "Hopper", "Dijkstra", "Liskov", "Knuth", "Hamilton", "Ritchie"]
    roles = ["Engineer", "Manager", "Analyst", "Director"]
    cities = ["London", "Warsaw", "New York", "Zurich"]

    data = []
    for i in range(num_rows):
        first = first_names[i % len(first_names)]
        last = last_names[i % len(last_names)]
        email = f"{first.lower()}.{last.lower()}@example.com"
        data.append([
            f"{first} {last}",
            random.choice(roles),
            f'<a href="mailto:{email}">{email}</a>',
            f"+48 {random.randint(500, 899)} {random.randint(100, 999)} {random.randint(100, 999)}",
            random.choice(cities),
            f"202{random.randint(0, 4)}-0{random.randint(1, 9)}",
        ])

    return pd.DataFrame(
        data, columns=["name", "role", "email", "phone", "city", "joined"]
    )


app = Flask(__name__)


@app.route("/")
def display_tables():
    """Render four DataFrames, each with a different dataset and configuration.

    ``?theme=narrow`` switches ALL four tables to the opt-in 'narrow' table
    theme - the switch lives in the page HTML, the theme itself is one
    render_opts key per table (a CSS layer: data, search and export are
    untouched).
    """
    theme = request.args.get("theme", "default")
    if theme not in THEMES:
        theme = "default"
    theme_opts = {"table_theme": theme} if theme != "default" else {}

    # Table 1: mixed-type dataset with default styling and column reorder.
    # add_scripts=True: this fragment also carries the DataTables CSS/JS
    # assets for tabs 1-3 - nothing is hardcoded in PAGE_TEMPLATE.
    table1_html = df2tables.render_inline(
        generate_random_dataframe(),
        table_attrs={"class": "display"},
        format_negatives=True,
        render_opts={"reorder": True, **theme_opts},
        add_scripts=True,
    )

    # Table 2: sales dataset with custom layout and numeric formatting
    cfg2 = {
        "caption": "Example of layout control - custom options passed to table",
        "pageLength": 25,
        "layout": {
            "topStart": "info",
            "top1End": "pageLength",
            "topEnd": "search",
        },
    }
    table2_html = df2tables.render_inline(
        generate_financial_dataframe(),
        precision=4,
        table_attrs={"class": "display compact hover"},
        format_negatives=["margin", "revenue"],
        render_opts=theme_opts or None,
        js_opts=cfg2,
    )

    # Table 3: wide matrix, fixed first column, scrollable, no pagination
    cfg3 = {
        "fixedColumns": {"start": 1},
        "language": {"searchPlaceholder": "Custom search text"},
        "caption": "Custom options passed to table",
        "paging": False,
        "responsive": False,
        "scrollCollapse": True,
        "scrollY": "60vh",
        "scrollX": "50vw",
    }
    table3_html = df2tables.render_inline(
        generate_wide_dataframe(),
        table_attrs={"class": "display"},
        render_opts={"load_column_control": False, **theme_opts},
        js_opts=cfg3,
    )

    # Table 4: self-contained inline table - add_scripts=True gives it its
    # own CSS/JS dependencies (a second copy on this page on purpose: the
    # fragment would work all by itself)
    table4_html = df2tables.render_inline(
        generate_contacts_dataframe(),
        add_scripts=True,
        table_attrs={"class": "display compact"},
        render_opts=theme_opts or None,
        js_opts={"pageLength": 5},
    )

    return render_template_string(
        PAGE_TEMPLATE,
        table1_html=table1_html,
        table2_html=table2_html,
        table3_html=table3_html,
        table4_html=table4_html,
        theme=theme,
        themes=THEMES,
    )


if __name__ == "__main__":
    app.run(debug=True)
