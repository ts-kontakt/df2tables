#!/usr/bin/python
# coding=utf8
"""
Optional visual themes for df2tables tables.

A theme is a pure CSS layer on top of the base DataTables layout. It is
selected with render_opts['table_theme'] and emitted inline (never linked),
so it works identically in full pages and in standalone fragments.

Each key of THEMES is also the class suffix: the table carries
``df2t-theme-<key>`` and the stylesheet below is scoped to that class.
"""

TABLE_THEME_PREFIX = "df2t-theme-"

# Dense theme: condensed face throughout, tight rows, zebra striping and
# per-column separators. The HEADER keeps the default look - only the font
# family changes (see the thead rule below). The thead/tbody level in every
# selector beats the base truncation rule by specificity, never by source order.
CONDENSED_CSS = (
    "/* df2tables theme: condensed */\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed {{\n"
    "  --df2t-ink:#0f172a; --df2t-ink2:#334155; --df2t-muted:#64748b;\n"
    "  --df2t-head:#f1f5f9; --df2t-head-border:#cbd5e1;\n"
    "  --df2t-line:#e2e8f0; --df2t-line-col:#f1f5f9;\n"
    "  --df2t-zebra:#f8fafc; --df2t-hover:#e0f2fe;\n"
    "  --dt-row_alpha-stripe:0; --dt-row_alpha-hover:0; --dt-column-ordering_alpha:0;\n"
    "  font-family:\"IBM Plex Sans Condensed\",\"Roboto Condensed\",\"Arial Narrow\",sans-serif;\n"
    "  font-size:12px; line-height:1.25; font-variant-numeric:tabular-nums;\n"
    "  font-feature-settings:\"tnum\" 1,\"zero\" 1; border-collapse:collapse;\n"
    "  border:none; border-top:1px solid var(--df2t-head-border);\n"
    "  border-bottom:1px solid var(--df2t-head-border);\n"
    "}\n"
    # Header = exactly the default style, only the face changes. Any
    # background/padding painted on 'thead td' also lands in DataTables 3's
    # zero-height width-measuring row (div.dt-scroll-sizing in a second thead
    # row) and shows up as a gray strip of extra cells under the header.
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed thead td {{\n"
    "  font-family:\"IBM Plex Sans Condensed\",\"Roboto Condensed\",\"Arial Narrow\",sans-serif;\n"
    "}\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed tbody td {{\n"
    # font-size is repeated on the cell: the template pins it there, so
    # inheritance from the table would not reach the cells.
    "  font-size:12px; padding:2.5px 6px; line-height:1.25; border-left:none;\n"
    "  border-bottom:1px solid var(--df2t-line);\n"
    "  border-right:1px solid var(--df2t-line-col);\n"
    "  white-space:nowrap; background:transparent; color:var(--df2t-ink);\n"
    "}\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed tbody td:last-child "
    "{ border-right:none; }\n"
    # Zebra and hover are painted as backgrounds; DataTables' own alpha-driven
    # shadows are zeroed above.
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed tbody tr:nth-child(even) td "
    "{ background:var(--df2t-zebra); }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed tbody tr:hover td "
    "{ background:var(--df2t-hover); }\n"
)

# Report-like typography with original-case column titles. Header borders
# intentionally match 'condensed' exactly: single bottom/right rules, no
# shadow, and no right rule on the last column.
NARROW_CSS = (
    "/* df2tables theme: narrow */\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow {{\n"
    "  --df2t-ink:#111; --df2t-ink2:#4b5563; --df2t-muted:#6b7280;\n"
    "  --df2t-head-border:#cbd5e1; --df2t-line:#e2e8f0;\n"
    "  --df2t-line2:#9aa3b0;\n"
    "  --df2t-head:#eef0f4; --df2t-zebra:#f7f8fa; --df2t-hover:#e6f0ff;\n"
    "  --dt-row_alpha-stripe:0; --dt-row_alpha-hover:0; --dt-column-ordering_alpha:0;\n"
    "  font-family:\"IBM Plex Sans Condensed\",\"Roboto Condensed\",\"Arial Narrow\",sans-serif;\n"
    "  font-size:12px; line-height:1.3; letter-spacing:.01em;\n"
    "  font-variant-numeric:tabular-nums lining-nums; font-feature-settings:\"tnum\" 1,\"lnum\" 1;\n"
    "  border-collapse:collapse; border:none; border-top:1px solid var(--df2t-head-border);\n"
    "  border-bottom:1px solid var(--df2t-head-border); margin:0;\n"
    "}\n"
    # Header = exactly the default style, only the face changes (same contract
    # as 'condensed'): any background/padding painted on 'thead td' also lands
    # in DataTables 3's zero-height width-measuring row (div.dt-scroll-sizing
    # in a second thead row) and shows up as a gray strip of extra cells under
    # the header.
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow thead td {{\n"
    "  font-family:\"IBM Plex Sans Condensed\",\"Roboto Condensed\",\"Arial Narrow\",sans-serif;\n"
    "}\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow tbody td {{\n"
    "  font-size:12.5px; padding:2px 5px; border:none;\n"
    "  white-space:nowrap; line-height:16px; background:transparent;\n"
    "  color:var(--df2t-ink);\n"
    "}\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow tbody td:first-child "
    "{ padding-left:4px; }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow tbody td:last-child "
    "{ padding-right:6px; }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow tbody tr:nth-child(even) td "
    "{ background:var(--df2t-zebra); }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow tbody tr:last-child td "
    "{ border-bottom:1px solid #c9ced6; }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow tbody tr:hover td "
    "{ background:var(--df2t-hover); }\n"
)

# Compact monospaced theme: IBM Plex Mono throughout, narrow metrics and
# compact cells. The HEADER keeps the default look - only the font family
# changes (see the thead rule below).
MONO_CSS = (
    "/* df2tables theme: mono */\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}mono {{\n"
    "  --df2t-ink:#101828; --df2t-ink2:#344054; --df2t-muted:#667085;\n"
    "  --df2t-head:#f2f4f7; --df2t-head-border:#d0d5dd; --df2t-line:#eaecf0;\n"
    "  --df2t-zebra:#f9fafb; --df2t-hover:#e6f0ff;\n"
    "  --dt-row_alpha-stripe:0; --dt-row_alpha-hover:0; --dt-column-ordering_alpha:0;\n"
    "  font-family:\"IBM Plex Mono\",ui-monospace,\"SFMono-Regular\",Consolas,\"Liberation Mono\",monospace;\n"
    "  font-size:11px; line-height:1.3; font-variant-numeric:tabular-nums;\n"
    "  font-feature-settings:\"tnum\" 1,\"zero\" 1; border-collapse:collapse;\n"
    "  border:none; border-top:1px solid var(--df2t-head-border);\n"
    "  border-bottom:1px solid var(--df2t-head-border);\n"
    "}\n"
    # Header = exactly the default style, only the face changes (same contract
    # as 'condensed'/'narrow'): painting 'thead td' also paints DataTables 3's
    # zero-height width-measuring row (div.dt-scroll-sizing in a second thead
    # row) and it shows up as a gray strip of extra cells under the header.
    f"table.dataTable.{TABLE_THEME_PREFIX}mono thead td {{\n"
    "  font-family:\"IBM Plex Mono\",ui-monospace,\"SFMono-Regular\",Consolas,\"Liberation Mono\",monospace;\n"
    "}\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}mono tbody td {{\n"
    "  font-size:11px; padding:2px 5px; border-left:none;\n"
    "  border-bottom:1px solid var(--df2t-line); white-space:nowrap;\n"
    "  background:transparent; color:var(--df2t-ink);\n"
    "}\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}mono tbody tr:nth-child(even) td "
    "{ background:var(--df2t-zebra); }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}mono tbody tr:hover td "
    "{ background:var(--df2t-hover); }\n"
)

THEMES = {"condensed": CONDENSED_CSS, "narrow": NARROW_CSS, "mono": MONO_CSS}
