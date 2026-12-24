# Tools and practical use

| Tool | Purpose | Use in this portfolio |
|---|---|---|
| Python 3 | General-purpose language and runtime | Cleaning, analysis, plots, clustering, scripts |
| Jupyter / Colab | Interactive, shareable notebooks | Learning exercises; Colab runs notebooks in a hosted runtime |
| Pandas | Tabular loading, filtering, grouping, missing data | Workbook preparation and transaction summaries |
| NumPy | Fast arrays and numerical operations | RFM transformations and numeric calculations |
| Matplotlib | Fine-grained static charting | Saved plots in `outputs/charts/` |
| Seaborn | Statistical plotting built on Matplotlib | Cluster scatter plots and heatmaps |
| scikit-learn | Preprocessing and machine learning | Scaling, K-Means, silhouette evaluation |
| Git | Local version history | Branches, staged changes, commits |
| GitHub | Remote repository and collaboration | Published portfolio, issues, pull requests |
| VS Code | Code editor with Python/Jupyter support | Editing scripts, notebooks, debugging, Git UI |

Install Python 3 from python.org or a trusted package manager. Create an isolated environment with `python -m venv .venv`, activate it, and install `pip install -r requirements.txt`. In VS Code select the `.venv` interpreter and install the Python and Jupyter extensions. Start `jupyter lab` to create notebooks, execute cells, add Markdown narratives, display DataFrames, and save charts. In Colab, upload or open notebooks from GitHub and install dependencies in a first cell.

Use `pd.read_csv` or `pd.read_excel` for flat files; use `.loc`, boolean masks, `.groupby().agg()`, `.isna()`, and `.drop_duplicates()` for common tabular tasks. NumPy offers `np.array`, vectorized arithmetic, and summary functions such as `np.mean`. Use Matplotlib and Seaborn for plots suited to the question, then label axes and units. Git records changes; GitHub hosts the remote repository.
