# Python Web Crawler

An asynchronous web crawler built in Python.

Given a starting website URL, this tool visits internal links on the same domain while limiting simultaneous requests and total pages crawled, then saves all collected data into a `report.json` file.

## Prerequisites

Before you start, make sure you have:

1. **Git** to download the repository.
2. **Python 3.12 or higher**.
3. **uv** (a fast Python package and project manager). If you do not have it installed yet, follow the official guide at [docs.astral.sh/uv](https://docs.astral.sh/uv/getting-started/installation/).

## Getting Started

1. **Clone the repository:**

```bash
git clone https://github.com/Denquiel/webcrawler.git
```

2. **Move into the project folder:**

```bash
cd webcrawler
```

3. **Install dependencies** (this automatically creates the `.venv` virtual environment and installs the required packages):

```bash
uv sync
```

## How to Run

Run the crawler from your terminal with this syntax:

```bash
uv run main.py <url> <max_concurrency> <max_pages>
```

### Arguments explained

- `<url>`: The starting web page to crawl (for example, `https://example.com`).
- `<max_concurrency>`: The maximum number of pages to fetch **at the same time**. A number between `3` and `5` is a safe starting point.
- `<max_pages>`: The **maximum total number of pages** to crawl before stopping automatically.

### Example

```bash
uv run main.py https://example.com 3 10
```

This crawls up to **10 pages** on the site, sending at most **3 requests at once**.

## Output (`report.json`)

When the crawl finishes, the program creates a `report.json` file in the project folder containing all crawled pages sorted alphabetically by URL.

Each entry in `report.json` looks like this:

```json
[
  {
    "url": "https://example.com/page",
    "heading": "Main Page Heading",
    "first_paragraph": "Text from the first paragraph found on the page.",
    "outgoing_links": [
      "https://example.com/another-page"
    ],
    "image_urls": [
      "https://example.com/image.png"
    ]
  }
]
```

## Running the Tests

The project includes unit tests for URL normalization and HTML data extraction. To run them:

```bash
uv run python -m unittest test_crawl
```

If everything passes, you will see `OK` at the end.

## Project Structure

- `main.py`: Entry point that reads command-line arguments, runs the crawler, and writes the report.
- `crawl.py`: Async crawler logic, HTTP fetching, HTML parsing, concurrency control, and page limit handling.
- `json_report.py`: Sorts the crawled page records and writes them to `report.json`.
- `test_crawl.py`: Unit tests for URL normalization and HTML extraction functions.
- `pyproject.toml`: Project metadata and dependency definitions.
