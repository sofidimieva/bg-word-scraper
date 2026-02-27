# Bulgarian Word Scraper

This project is a Python-based web scraper designed to extract a comprehensive list of Bulgarian words from the online dictionary at `slovored.com`. It uses a Jupyter Notebook for easy execution and debugging.

## Features

- Scrapes words sequentially from `slovored.com`.
- Saves all scraped words into a `words.txt` file.
- Implements a checkpoint system (`lastCheckpoint.txt`) to resume scraping from the last successful point if interrupted.
- Includes utility functions for parsing HTML and handling files.

## Requirements

- Python 3.x
- Jupyter Notebook or JupyterLab
- The following Python packages:
  - `requests`
  - `beautifulsoup4`

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/sofidimieva/bg-word-scraper.git
    cd bg-word-scraper
    ```

2.  Install the required Python packages:
    ```bash
    pip install requests beautifulsoup4 jupyter
    ```

## Usage

1.  Start Jupyter Notebook or JupyterLab from your terminal in the project directory:
    ```bash
    jupyter notebook
    ```
    or
    ```bash
    jupyter lab
    ```

2.  Open the `scraper.ipynb` notebook in your browser.

3.  **To start fresh:** Run the "Reset" cell to delete any existing `words.txt` and `lastCheckpoint.txt` files.

4.  **To run the scraper:** Execute the `main_scraper_loop()` cell. The scraper will start from the beginning or resume from the last checkpoint.

5.  The scraped words will be appended to `words.txt`. You can monitor the progress in the notebook's output.

6.  To stop the scraper, you can interrupt the kernel in Jupyter. The current progress will be saved, and you can resume later by re-running the `main_scraper_loop()` cell.
