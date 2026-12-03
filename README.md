# df2tables - Pandas & Polars DataFrames to Interactive HTML Tables

[![PyPI version](https://img.shields.io/pypi/v/df2tables.svg)](https://pypi.org/project/df2tables/)

`df2tables`'s main job is to **present and make DataFrames easy to explore**: hand it a **Pandas** or **Polars** DataFrame and get back an interactive table you can browse locally - as a self-contained HTML file that opens straight in your browser, no server needed - or inline in a notebook (Jupyter, VS Code notebooks, marimo). It's also built to embed seamlessly into Flask, Django, FastAPI, or any web framework for the cases where you do want one, and is powered by [DataTables](https://datatables.net/), a mature JavaScript table library, under the hood.

By rendering tables directly from JavaScript arrays, this tool delivers **fast performance and compact file sizes**, enabling smooth browsing of large datasets while maintaining full responsiveness. For datasets where you'd rather not embed the rows at all, `render_ajax()` lets the same table fetch its data from an API endpoint at runtime instead - see [Main Functions](#main-functions).

**Zero dependencies** - you just need `pandas` ***or*** `polars` installed (you don’t need pandas if using polars).

Converting a DataFrame to an interactive table takes just one function call:

```python
render(df, **kwargs)
# or for web frameworks:
render_inline(df, **kwargs)
# or, to fetch rows from an API endpoint at runtime instead of embedding them:
render_ajax(df, data_url, **kwargs)
```

## Features

- Converts `pandas` and `polars` DataFrames into interactive standalone HTML tables
- **Web Framework Ready**: Specifically designed for easy embedding in Flask, Django, FastAPI, and other web frameworks
- **On-demand / AJAX loading**: `render_ajax()` renders a table whose rows are fetched from an API endpoint at runtime (paired with `to_js_array()` on the server side) instead of being embedded in the page at generation time
- Browse **large datasets** using filters and sorting
- Works **independently of Jupyter** or a running web server (though [notebook](#rendering-in-notebook) rendering is supported)
- Useful for training dataset inspection and feature engineering: Quickly browse through large datasets, identify outliers, and catch data quality issues interactively
- **Customization**: [Configuring DataTables from Python](#configure-datatables-directly-from-python-using-js_opts)

## Screenshots

![df2tables demo with 1,000,000 rows](https://raw.githubusercontent.com/ts-kontakt/df2tables/main/df2tables-big.gif)

A standalone HTML file containing a JavaScript array as data source for DataTables has several advantages. For example, you can browse quite large datasets locally.

The column control feature provides dropdown filters for categorical data and search functionality for text columns, enhancing data exploration capabilities through the excellent [DataTables Column Control extension](https://datatables.net/extensions/columncontrol/).

*Note: By default, filtering is enabled for all non-numeric columns.*

## Quick Start

The simplest function call with default arguments is:

```python
import df2tables as df2t

df2t.render(df, to_file='df.html')
```

## Installation

```bash
pip install df2tables
```

### Sample DataFrame

```python
# Render a sample DataFrame; returns the output file path (and opens it in the browser)
output_path = df2t.render_sample_df(to_file="sample_table.html")

# Polars sample instead of the pandas default
output_path = df2t.render_sample_df(df_type="polars", to_file="sample_table_pl.html")
```
*The underlying generator, `get_sample_df(df_type="pandas", size=50, seed=None)`, is also available directly if you just want the sample DataFrame without rendering it - pass `seed=<int>` for a reproducible frame.*

### Rendering in notebook
```python
from df2tables import render_nb

render_nb(df)                 # interactive table inside an iframe
render_nb(df, height=800)     # taller iframe
render_nb(df, iframe=False)   # render inline, without the iframe wrapper
```
*`df2t.show` is an alias for `render_nb`. Notebook rendering is currently supported in Jupyter, VS Code notebooks and marimo.*

Every notebook table gets a unique table ID and the DataTables logo is disabled,
even when `render_opts` is omitted. With `iframe=False`, multiple tables can
therefore share one notebook page without ID collisions. Other caller-provided
`render_opts` are preserved.

## Main Functions

### render

```python
df2t.render(
    df: pd.DataFrame | pl.DataFrame,
    to_file: str = "datatable.html",
    title: str = "",
    startfile: bool = True,
    precision: int = 2,
    format_negatives: Union[bool, List[str], Tuple[str], Set[str]] = False,
    buttons: Union[bool, List[str]] = False,
    render_opts: Optional[dict] = None,
    js_opts: Optional[dict] = None,
    templ_path: str = TEMPLATE_PATH,
    **kwargs
) -> Union[str, None]
```

**Parameters:**

- `df`: Input pandas or polars DataFrame
- `to_file`: Output HTML file path (default: "datatable.html"). If `None`, returns HTML string instead of writing file
- `title`: Title for the HTML table (default: "")
- `startfile`: If `True`, automatically opens the generated HTML file in default browser (default: True)
- `precision`: Number of decimal places for floating-point numbers. Must be a non-negative integer (default: 2)
- `format_negatives`: Configure negative number formatting with color-coded HTML (negative values in red):
  - `False`: No special formatting (default)
  - `True`: Auto-detect and format all numeric columns containing negative values
  - `List/Tuple/Set[str]`: Format only specified column names (spaces in column names should be replaced with underscores)
- `buttons`: List of DataTables button types to add to the toolbar (e.g., `['copy', 'csv', 'excel', 'pdf']`). Requires DataTables Buttons extension (default: False)
- `render_opts`: Dictionary of additional rendering configuration options (see below for available options)
- `js_opts`: Dictionary of [DataTables configuration options](https://datatables.net/reference/option/) to customize table behavior (e.g., pagination, scrolling, layout, language) (default: None)
- `templ_path`: Path to custom HTML template (uses default if not specified)
- `**kwargs`: **Deprecated** - Passing `load_column_control`, `display_logo`, or the old `num_html` name directly is deprecated and will be removed in a future version. Use `render_opts={'load_column_control': ...}` and `format_negatives=...` instead - see [Deprecated Arguments](#deprecated-arguments)

**Available `render_opts` options:**

- `locale_fmt` (bool): Enable locale-based number formatting (default: False)
- `load_column_control` (bool): Enable the DataTables ColumnControl extension, which adds the per-column order/search icons and dropdown filters described above. When `False`, that per-column UI is omitted (default: True)
- `reorder` (bool): Enable column reordering functionality. Requires `load_column_control=True` (default: False)
- `dropdown_select_threshold` (int): Maximum number of unique values for a column to get a dropdown filter instead of a text filter. Applies to integer and non-numeric (string/categorical) columns; floating-point columns always get a text filter regardless of this threshold (default: 9)
- `table_id` (str): HTML ID for the table element in the generated page (default: `"pd_datatab"`). Inline fragments use their own automatic ID unless this option is set explicitly.
- `unique_id` (bool): Generate unique UUID-based table ID for multiple tables on one page (default: False; takes precedence over `table_id`; `table_attrs['id']` has final precedence in fragments)
- `default_table_class` (str): CSS classes for the table element in the generated page (default: "display compact hover order-column")
- `add_expand_btn` (bool): Add expand/collapse button for row details (default: True)
- `display_logo` (bool): Display DataTables logo (default: False)
- `scroll_x` (bool): Enable horizontal scrolling (default: True)
- `scroll_y` (str | None): Vertical scrolling height, e.g. `"70vh"`; set to `None` to disable (default: "70vh")
- `scroll_collapse` (bool): Collapse the container height when there are fewer rows than `scroll_y` (default: True)
- `list_preview` (int): How many elements of a list/dict cell are shown in its basic preview before the tail is elided (default: 5)
- `paging_warn_limit` (int | None): Row-count threshold for the in-page performance warning when paging is disabled; `None` keeps the template default (500) (default: None)
- `fragment_css` (bool): Include the portable layout `<style>` block in inline fragments; set to `False` when the host page styles the table itself (default: True)
- `table_theme` (str | None): Apply a visual theme - `"condensed"`, `"narrow"` or `"mono"`; `None` is the built-in look (see [Table themes](#table-themes)) (default: None)

**Returns:**

- File path (str) if `to_file` is specified and the file is successfully written
- HTML string if `to_file=None`

**Raises:**

- `ValueError`: If `precision` is not a non-negative integer, the DataFrame type is unsupported, or the DataFrame cannot be processed
- `TypeError`: If `render_opts`, `js_opts`, `buttons`, or `format_negatives` have the wrong type
- `UserWarning`: For unknown keyword arguments passed to the function (a warning, not fatal)
- `FileNotFoundError`: If `templ_path` does not exist
- `RuntimeError`: If the template cannot be read or rendered
- `OSError`: If the output file at `to_file` cannot be written

> All of the above raise unconditionally - see [Error Handling](#error-handling).

---

### render_inline

```python
df2t.render_inline(
    df: pd.DataFrame | pl.DataFrame,
    table_attrs: Optional[Dict] = None,
    add_scripts: bool = False,
    **kwargs
) -> str
```

**Parameters:**

This function is designed for integration with web applications and has the following characteristics:

- Returns only the `<table>` markup and the associated JavaScript
- Excludes `<html>`, `<head>`, and `<body>` tags
- Useful for pages with multiple tables, as you can assign unique IDs via the `table_attrs` dictionary (e.g., `{'id': 'my-unique-table'}`)
- By default (`add_scripts=False`), the snippet does not include the DataTables library or its extension assets - you must include them manually in your host HTML page for the table to work. Set `add_scripts=True` to prepend the CDN `<link>`/`<script>` assets to the returned snippet.

The **`table_attrs`** argument accepts a dictionary of HTML table attributes, such as an ID or CSS class. This is especially useful for multiple tables on a single page (each must have a different ID). Both fragment APIs use the same ID policy: `table_attrs['id']` wins; otherwise `unique_id=True` generates a UUID, an explicitly supplied `render_opts['table_id']` is used, and with neither option the fragment gets a fresh short ID. The full-page default `pd_datatab` is not used for fragments. A pinned ID is yours to keep unique on the page.

**Note:** Some arguments from `render()` are not applicable here, such as `title`, `display_logo`, or `startfile`, because the returned HTML contains only the table element and its initialization script.

**Fragment stylesheet:** a fragment ships a small `<style>` block of its own with the table *layout* rules (content-wide table, margin reset, cell truncation), scoped to `table.dataTable.df2t` so the host page's tables are never touched. Turn it off with `render_opts={"fragment_css": False}` when the host page styles the table itself; the AJAX loader CSS still ships. To override a single declaration, use a more specific host rule, e.g. `#my-page .df2t td { max-width: 30em }`.

**Example:**

See an example of multiple tables with different configuration options placed in separate tabs (jQuery UI Tabs): [flask_multiple_tables_tabs.py](https://github.com/ts-kontakt/df2tables/blob/main/flask_multiple_tables_tabs.py)


*Note: Pandas DataFrame indexes are not rendered by default. If you want to enable indexes in an HTML table, simply call `df2tables.render(df.reset_index(), args...)`*

---

### render_ajax

```python
df2t.render_ajax(
    df: pd.DataFrame | pl.DataFrame,
    data_url: str,
    to_file: Optional[str] = None,
    title: str = "",
    startfile: bool = True,
    precision: int = 2,
    format_negatives: Union[bool, List[str], Tuple[str], Set[str]] = False,
    buttons: Union[bool, List[str]] = False,
    button_label: str = "Load data",
    autoload: bool = False,
    fetch_opts: Optional[dict] = None,
    status_messages: Optional[dict] = None,
    render_opts: Optional[dict] = None,
    js_opts: Optional[dict] = None,
    templ_path: str = TEMPLATE_PATH,
    full_page: bool = False,
    add_scripts: bool = False,
    table_attrs: Optional[dict] = None,
    **kwargs
) -> str
```

Renders a table whose rows are fetched at runtime from `data_url` via the browser's Fetch API, instead of being embedded in the HTML. `df` is only used to derive the column definitions and options - the actual data is served separately, typically with [`to_js_array()`](#to_js_array).

It's generated from the exact same template as `render()`: the AJAX loader lives in dedicated regions that `render()` strips out and `render_ajax()` fills in, so there's no second template file to maintain.

By default it returns an **inline fragment**, the same shape as `render_inline()` - unlike `render()`, whose default is a full standalone page. Pass `full_page=True` for a complete HTML document instead.

**Parameters:**

- `df`: pandas or polars DataFrame (used to derive columns and options only - rows are never embedded)
- `data_url`: URL of the endpoint returning the row data as JSON
- `to_file`: output file path; if `None` (the default), the HTML fragment/document is returned as a string instead of written to disk
- `title`: page title, used only when `full_page=True` (ignored for the inline fragment)
- `startfile`: open the generated file in the browser after writing (default: True)
- `precision`, `format_negatives`, `buttons`, `render_opts`, `js_opts`: same meaning as in [`render()`](#render)
- `button_label`: label of the "load data" button, used only when `autoload=False` (default: "Load data")
- `autoload`: if `True`, rows are fetched immediately with no button - a pulsing "Loading data…" indicator is shown, with a Retry button shown only on failure. If `False` (default), the rows are fetched on click of the `button_label` button
- `fetch_opts`: dict merged into the `fetch()` call's options (defaults to `{"credentials": "same-origin"}`)
- `status_messages`: texts of the loader status line. `None` (default) = English defaults; `False` = every message switched off; or a dict overriding single entries. An empty string switches that message off. The texts are **HTML** and support the placeholders `{n}` (row count) and `{error}` (error message), so a fully translated page is one argument away:

  | key | default |
  |---|---|
  | `loading` | `Loading data…` (the spinner is prepended) |
  | `loaded` | `Loaded <strong>{n}</strong> rows.` |
  | `error` | `Failed to load data: {error}` |
  | `retry` | `Retry` — `''` also means the autoload Retry button is never created |

  ```python
  # hide the redundant "Loaded N rows." (the page has its own KPI counters)
  df2t.render_ajax(df, "/api/table", status_messages={"loaded": ""})
  # Polish page, everything translated
  df2t.render_ajax(df, "/api/table", status_messages={
      "loading": "Trwa łączenie z CDN…",
      "loaded": "Załadowano <strong>{n}</strong> wierszy.",
      "error": "Nie udało się pobrać danych: {error}",
      "retry": "Ponów",
  })
  # a silent loader (no status line at all)
  df2t.render_ajax(df, "/api/table", autoload=True, status_messages=False)
  ```
- `templ_path`: path to the HTML template - a custom template must contain the same comnt tags as the bundled `datatable_templ.html`, **including the AJAX loader regions and the `data_url` / `button_label` / `autoload` / `fetch_opts` tags** (see [Custom Templates](#custom-templates)). The `msg_loading` / `msg_loaded` / `msg_error` / `msg_retry` tags are optional: an older template without them simply keeps its own hard-coded texts (no error)
- `full_page`: return a complete standalone HTML document instead of the default inline fragment
- `add_scripts`: prepend the DataTables CDN `<link>`/`<script>` block (inline mode only; default: False)
- `table_attrs`: extra HTML attributes for the `<table>` element (inline mode only). Uses the same ID policy as `render_inline()`: `table_attrs['id']`, else `unique_id=True`, else an explicit `render_opts['table_id']`, else a fresh short ID

**Returns:**

- `str`: file path if `to_file` is set, otherwise the HTML fragment (or full document, if `full_page=True`)

**Raises:**

- `TypeError`: If `data_url` is not a string/path, or `render_opts`/`js_opts`/`buttons`/`format_negatives` have the wrong type
- `ValueError`: If `precision` is invalid or the DataFrame type is unsupported
- `FileNotFoundError` / `RuntimeError`: template problems - including a custom `templ_path` missing one of the required AJAX tags
- `OSError`: If `to_file` is set and the output file cannot be written
- `UserWarning`: If `to_file` is set without `full_page=True` - in that case the *fragment* (not a full page) gets written to that path, which is rarely what you want for a standalone file

**Example (Flask):**

```python
from flask import Flask, Response
import df2tables as df2t

app = Flask(__name__)

@app.route("/")
def index():
    frag = df2t.render_ajax(df, "/api/table")   # inline fragment, click-to-load button
    return f"<html><body>{frag}</body></html>"

@app.route("/api/table")
def api_table():
    return Response(df2t.to_js_array(df), mimetype="application/json")
```

The endpoint at `data_url` should return JSON in one of two shapes: a bare array of rows (`[[1, "a", 3.5], [2, "b", 4.1]]`) or an object with `data` (`{"data": [...]}`). `to_js_array(df)` produces this payload with the same column ordering, rounding, and `NaN`/`inf` handling as `render()`.

---

### to_js_array

```python
df2t.to_js_array(
    df: pd.DataFrame | pl.DataFrame,
    precision: int = 2,
    raw: bool = False,
    list_preview: int = 5
) -> Union[str, list]
```

Converts a pandas/polars DataFrame to a JavaScript array-of-arrays (strict JSON), in exactly the shape consumed by pages rendered with [`render_ajax()`](#render_ajax). Intended for Flask/FastAPI/Django endpoints serving data to those pages.

**Parameters:**

- `df`: pandas or polars DataFrame
- `precision`: rounding precision for float columns, same meaning as in `render()` (default: 2)
- `raw`: if `True`, returns the plain (already labelled) Python list of lists instead of a JSON string - convenient for frameworks that JSON-encode the response themselves, e.g. Flask's `jsonify()` (default: False)
- `list_preview`: how many elements of a list/dict cell are shown in its basic preview (default: 5)

**Returns:**

- `str`: JSON string like `'[[1,"a",3.5],[2,"b",4.1]]'` (default)
- `list`: the underlying list of lists, when `raw=True`

Missing values of every flavour (`None`, `pd.NA`, `NaT`, ...) carry the single `"NA"` label; non-finite floats keep their names (`"NaN"`, `"inf"`, `"-inf"`). List/dict cells show a bounded basic preview like `'[0, 1, 2, 3, 4, ...]'`. No bare `NaN`/`Infinity` token is ever emitted, so the result always round-trips through `JSON.parse()` / `jsonify()` without error.

**Example (Flask):**

```python
@app.route("/api/table")
def api_table():
    return Response(df2t.to_js_array(df), mimetype="application/json")

# or, letting Flask do the JSON encoding:
@app.route("/api/table")
def api_table():
    return jsonify(df2t.to_js_array(df, raw=True))
```

## Error Handling

### Exceptions from render() and render_ajax()

`render()` and `render_ajax()` always raise on problems - bad arguments, an unreadable or incompatible template, or (when `to_file` is set) an output path that can't be written. This applies regardless of whether `to_file` is set. Wrap calls in `try`/`except` if you want to handle failures instead of letting them propagate:

```python
try:
    df2t.render(df, to_file="out/report.html")
except (ValueError, TypeError, FileNotFoundError, RuntimeError, OSError) as e:
    print(f"Could not render table: {e}")
```

Only genuinely unknown keyword arguments are non-fatal - they emit a `UserWarning` and are ignored rather than raising. Unknown `render_opts` keys likewise emit a `UserWarning` and have no effect.

### Deprecated Arguments

The following are kept for backward compatibility but will be removed in a future version, and each emits a `DeprecationWarning`:

- `load_column_control` and `display_logo` as direct keyword arguments to `render()` / `render_ajax()` - pass them inside `render_opts={...}` instead
- `num_html` - renamed to `format_negatives`; pass `format_negatives=...` instead
- `load_datatables()` - **removed** (it was a no-op and hasn't been needed since v0.1.8); any remaining import of it now fails - just delete it

## Changelog

### 0.5.0

- Rendering internals share one table-variable pipeline and one fragment
  attribute policy; AJAX fragments no longer render and discard a full page.
- Pandas preparation skips the unused `nunique()` calculation for float
  columns, and Polars preparation avoids a redundant `clone()`.
- `render_nb()` always forces a unique table ID and disables the logo while
  preserving other caller options.
- Added the compact IBM Plex Mono `mono` theme. Reworked `narrow` around the
  ATH report's condensed typography, compact cells and zebra rows, keeping
  column titles in their original case.
- All three themes keep the DEFAULT header styling and only switch the
  header's font family to the theme face and its font size to 11px (a styled
  header made DataTables 3's width-measuring row show as a gray strip of
  extra cells under the header).

## Table themes

A ready-made visual style can be switched on with one option, in all three
modes (`render()`, `render_inline()`, `render_ajax()`):

```python
df2tables.render(df, render_opts={"table_theme": "condensed"})
```

Built-in themes (`list(df2tables.THEMES)`):

- **`condensed`** — dense look: condensed face throughout, zebra striping,
  per-column separators. The header keeps the default styling; only its font
  changes (family + 11px size).
- **`narrow`** — compact ATH-report styling: IBM Plex Sans Condensed
  throughout, tight cells and zebra rows. The header keeps the default
  styling (only the font changes: family + 11px size); column titles keep
  their original case.
- **`mono`** — compact IBM Plex Mono styling with narrow, fixed-width metrics,
  tabular figures and zebra rows. The header keeps the default styling (only
  the font changes: family + 11px size); column titles keep their original
  case.

For example:

```python
df2tables.render(df, render_opts={"table_theme": "mono"})
```

The themes name IBM Plex Mono / IBM Plex Sans Condensed in their font stacks;
the package does not download fonts. Install the IBM Plex fonts locally or load
them in the host page when those exact faces are required. Otherwise the CSS
falls back to the listed system monospace/condensed fonts.

A theme is a pure CSS layer on top of the layout — it never touches the data
or the DataTables features, works in fragments and full pages alike, and is
scoped to the table's own class (self-contained, no external font requests).
Widget chrome (search box, pager, …) and number formatting are not themed.

## Configure DataTables directly from Python using `js_opts`

Customize DataTables behavior directly from Python using the `js_opts` parameter. This allows you to control [DataTables options](https://datatables.net/reference/option/) and [features](https://datatables.net/reference/feature/) without modifying the HTML template.

### Basic Usage

Simply pass a dictionary of DataTables options to the `js_opts` parameter in the `render` or `render_inline` function.

### Examples


#### 1.  Customize Layout and Language

Rearrange control elements (such as the search bar and info display) using the `layout` option, or localize text:
```python
custom_cfg = {
    "language": {
        "searchPlaceholder": "Search in all text columns"
    },
    "pageLength": 25, # number of table rows showing
    "layout": {
        "topStart": "info",
        "top1Start": "pageLength",
        "topEnd": "search",
        "bottomEnd": "paging"
    }
}
df2t.render(df, js_opts=custom_cfg, to_file="localized_table.html")

```
#### 2. Replace Paging with Scrolling

Disable pagination and enable vertical and horizontal scrolling for easier navigation of large datasets.

_Note_: Using `scrollY` with disabled `paging` can be slow for large DataFrames. Rendering more than 500 rows with `paging: False` also triggers a performance-warning banner in the browser - raise or lower that threshold with `render_opts={"paging_warn_limit": N}`.
```python
scroll_cfg = {
    "paging": False, # slow for large tables
    "scrollCollapse": False,
    "scrollY": '50vh',
    "scrollX": "70vw"
}
df2t.render(df, js_opts=scroll_cfg, to_file="scrolling_table.html")
```
#### 3. Freeze Columns with FixedColumns

For wide datasets, it can be useful to keep one or more columns visible while horizontally scrolling through the table. DataTables provides this functionality through the FixedColumns extension.
```python
fixed_col_cfg = {
    "fixedColumns": {
        "left": 1  # Pins the leftmost column in place
    },
    "scrollCollapse": True,  # Collapses the container height if there are fewer rows than scrollY
    "scrollY": "60vh",       # Restricts vertical height to 60% of the viewport height
    "scrollX": "50vw",       # Restricts horizontal width to 50% of the viewport width
    "responsive": False      # Must be False; responsive mode prevents horizontal scrolling fields
}
df2t.render(df, js_opts=fixed_col_cfg, to_file="fixed_columns_table.html")
```
**Note on Dependencies:** The FixedColumns feature requires the DataTables FixedColumns extension assets to be loaded. If you are using `render_inline()`, make sure you explicitly include the appropriate CSS and JS extension scripts in your base HTML template.

### Invalid or Unsupported Options

Invalid keys are ignored by DataTables, so malformed or non-existent options **usually** will not break table rendering.

**Note**: While invalid keys should be ignored, using a valid key with an incorrect *value type* may still cause an error in the browser's JavaScript console.

### Available Configuration Options

**Important Notes**

Some DataTables options require additional extensions (e.g., FixedColumns or FixedHeader). When using render(), availability depends on the extensions loaded by the default template. When using render_inline(), you must ensure the required DataTables extensions are loaded by your application. Otherwise, the related options will be ignored or may generate JavaScript console warnings.

Start with core features such as `layout` or `language` before exploring more advanced configurations. For the full reference:

  * [Feature Reference](https://datatables.net/reference/feature/)
  * [Configuration Options Reference](https://datatables.net/reference/option/)
  * [Layout Configuration](https://datatables.net/reference/option/layout)
  * [Language configuration](https://datatables.net/reference/option/language)

## Additional Notes

### Column Name Formatting

For better readability in table headers, `df2tables` automatically converts underscores to spaces in column names. This improves word wrapping and prevents excessively wide columns.

To disable this automatic word wrapping behavior, add the following CSS to your custom template:

```css
span.dt-column-title {
    white-space: nowrap;
}
```

### Bulk Dataset Processing

For exploratory data analysis across multiple datasets, you can generate tables programmatically.
The example below uses the [vega_datasets](https://github.com/altair-viz/vega_datasets) package, which provides easy access to a variety of sample datasets commonly used in data visualization and analysis.

*Note: Install vega_datasets with `pip install vega_datasets` to run this example.*

[Quick Browse First 10 Vega Datasets](https://github.com/ts-kontakt/df2tables/blob/main/bulk_dataset_processing.py)

### Data Type Handling

The module includes handling for:

- **JSON serialization**: Custom encoder handles complex pandas or Python data types
- **Column compatibility**: Automatically converts problematic column types to string representation

### Offline Usage
*Note: "Offline" viewing assumes internet connectivity for CDN resources - DataTables core (v3, dependency-free: no jQuery needed), the DataTables extensions in use (Buttons, ColReorder, ColumnControl, FixedColumns). For truly offline usage, modify the template to reference local copies of these libraries instead of CDN links.*

## Appendix: Template Customization

Templates use [comnt](https://github.com/ts-kontakt/comnt), a minimal markup system based on HTML/JS comments.

### Custom Templates

Copy and modify `datatable_templ.html` to apply custom styling or libraries, then pass the new template path to `templ_path`.

`render()` and `render_ajax()` are both generated from that **single** template. The AJAX loader lives in its own comnt regions (`ajax_js` / `ajax_css`) plus the `data_url` / `button_label` / `autoload` / `fetch_opts` tags - `render()` strips these out, while `render_ajax()` fills them in. If you maintain a custom template and plan to use it with `render_ajax()`, keep those regions and tags intact; a template missing them will raise when `render_ajax()` tries to fill them in.

### Handle Pandas MultiIndex Columns (Experimental)

MultiIndex columns are automatically flattened with underscore separation.

## License

MIT License  
© Tomasz Sługocki
