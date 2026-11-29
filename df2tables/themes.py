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

# Dense theme: condensed face throughout, tight rows, zebra striping and a
# bordered header band. The thead/tbody level in every selector beats the base
# truncation rule by specificity, never by source order.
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
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed thead td {{\n"
    "  background:var(--df2t-head); color:var(--df2t-ink2);\n"
    "  font-family:\"IBM Plex Sans Condensed\",\"Roboto Condensed\",\"Arial Narrow\",sans-serif;\n"
    "  font-size:10px; font-weight:600; text-transform:uppercase; letter-spacing:.03em;\n"
    "  line-height:1.15; white-space:pre-line; text-align:left; vertical-align:bottom;\n"
    # The template pins its own header padding, so this scoped !important
    # keeps the header identical in a full page and in a fragment.
    "  padding:4px 4px !important;\n"
    "  border-bottom:1px solid var(--df2t-head-border);\n"
    "  border-right:1px solid var(--df2t-line);\n"
    "}\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed thead td:last-child "
    "{ border-right:none; }\n"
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
    # Header controls hug the title (same packing as 'narrow').
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed .dt-column-header "
    "{ justify-content:flex-start!important; gap:0; "
    "width:fit-content; max-width:100%; }\n"
    # The .dt-column-header step outranks DataTables' flex-grow:1 on the title.
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed .dt-column-header .dt-column-title "
    "{ flex:0 1 auto!important; width:min-content; font-size:10px; "
    "white-space:pre-line; letter-spacing:.03em; }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed .dtcc "
    "{ gap:0; margin-left:2px; }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}condensed .dtcc .dtcc-button "
    "{ padding:1px; }\n"
)

# Booktabs-like theme: the text keeps the default face and only the header
# band switches to the condensed face. No zebra, no vertical rules; a rule
# above and below the header band and a lighter one per row.
NARROW_CSS = (
    "/* df2tables theme: narrow */\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow {{\n"
    "  --df2t-ink:#101828; --df2t-ink2:#344054; --df2t-muted:#667085;\n"
    "  --df2t-line:#ebeef1; --df2t-line-col:#edf0f3; --df2t-line2:#d4dae1;\n"
    "  --df2t-head:#f8f9fb; --df2t-hover:#f2f7ff;\n"
    "  --dt-row_alpha-stripe:0; --dt-row_alpha-hover:0; --dt-column-ordering_alpha:0;\n"
    # Body cells keep the default face; only the header band is condensed.
    "  font-family:Arial,Helvetica,sans-serif;\n"
    "  font-size:13px; line-height:1.35; color:var(--df2t-ink);\n"
    "  font-variant-numeric:tabular-nums;\n"
    "  border-collapse:collapse; border:none; border-top:1px solid var(--df2t-line2);\n"
    "  border-bottom:1px solid var(--df2t-line2); margin:0;\n"
    "}\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow thead td {{\n"
    "  background:var(--df2t-head); color:var(--df2t-ink2);\n"
    "  font-family:\"IBM Plex Sans Condensed\",\"Roboto Condensed\",\"Arial Narrow\",sans-serif;\n"
    "  font-size:10px; font-weight:600; text-transform:uppercase; letter-spacing:.06em;\n"
    "  line-height:1.15; text-align:left; vertical-align:bottom; white-space:normal;\n"
    "  padding:4px 4px !important;\n"
    "  border-bottom:1px solid var(--df2t-line2);\n"
    "  border-right:1px solid var(--df2t-line);\n"
    "}\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow thead td:last-child "
    "{ border-right:none; }\n"
    # Every body cell uses the same face; figures stay aligned through
    # font-variant-numeric on the table.
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow tbody td {{\n"
    "  padding:3px 8px; border-left:none; border-bottom:1px solid var(--df2t-line);\n"
    "  border-right:1px solid var(--df2t-line-col);\n"
    "  white-space:nowrap; line-height:1.3; background:transparent;\n"
    "  color:var(--df2t-ink);\n"
    "}\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow tbody td:last-child "
    "{ border-right:none; }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow tbody tr:last-child td "
    "{ border-bottom-color:var(--df2t-line2); }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow tbody tr:hover td "
    "{ background:var(--df2t-hover); }\n"
    # Header controls hug the title: the group shrink-wraps and the title is
    # pinned to its longest line, so no slack collects between text and icons.
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow .dt-column-header "
    "{ justify-content:flex-start!important; gap:0; "
    "width:fit-content; max-width:100%; }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow .dt-column-header .dt-column-title "
    "{ flex:0 1 auto!important; width:min-content; font-size:10px; "
    "white-space:normal; letter-spacing:.06em; }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow .dtcc "
    "{ gap:0; margin-left:2px; }\n"
    f"table.dataTable.{TABLE_THEME_PREFIX}narrow .dtcc .dtcc-button "
    "{ padding:1px; }\n"
)

THEMES = {"condensed": CONDENSED_CSS, "narrow": NARROW_CSS}
