"""
Bulk dataset processing example for df2tables.

Iterates over built-in datasets from ``vega_datasets`` and renders each as
an interactive HTML DataTable. 

Requirements
------------
pip install vega_datasets

Note
----
df2tables can handle datasets above 100k rows, but this demo only processes
datasets with fewer than 100k rows to avoid generating overly large files.
"""

from vega_datasets import data

import df2tables as df2t

# NOTE: render() defaults to startfile=True - which would open many browser
# tabs at once in a bulk run. We pass startfile=False explicitly below, so
# this script only writes the HTML files to disk.

for dataset_name in sorted(name for name in dir(data) if not name.startswith("_"))[:10]:
    dataset_func = getattr(data, dataset_name)
    try:
        df = dataset_func()
        print(f"{dataset_name}: {len(df.index)} rows")

        if len(df.index) < 100_000:
            df2t.render(
                df,
                title=f"Dataset: {dataset_name}",
                to_file=f"{dataset_name}.html",
                startfile=False,  # set to True to open each file automatically
            )
    except Exception as e:
        print(f"Error processing {dataset_name}: {e}")
