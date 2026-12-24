# GitHub Explorer

A small Python command-line tool that searches GitHub repositories by keyword and saves the top results to a text file.

## Features

- Search GitHub repositories by any keyword
- Shows each repository's name, star count and main language
- Saves the results to a `.txt` file in an `output` folder
- Uses the public GitHub REST API (no login needed)

## Requirements

- Python 3.8 or newer
- The `requests` library (installed from `requirements.txt`)

## Setup

```
git clone https://github.com/pratik-davang-devE/github-explorer.git
cd github-explorer
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On Mac or Linux, activate with `source .venv/bin/activate` instead.

## Usage

```
python main.py
```

Enter a search word when asked, for example `pandas`.

## Example output

```
What do you want to search: pandas
pandas | stars: 50914 | language: Python
pandas_exercises | stars: 13431 | language: Jupyter Notebook
joyful-pandas | stars: 5236 | language: Jupyter Notebook
...
File saved to output\pandas.txt
```

## How it works

1. Asks for a search term
2. Sends a request to the GitHub Search API with the `requests` library
3. Reads the JSON response and prints the name, stars and language of each result
4. Saves the same lines to `output/<search term>.txt`

## Project structure

```
github-explorer/
├── main.py            # the program
├── requirements.txt   # dependencies
├── .gitignore         # files Git should ignore
└── output/            # results are saved here (created automatically)
```

## Notes

- GitHub allows about 60 unauthenticated requests per hour. If you see a 403 error, wait a while and try again.
- Search terms are cleaned so they are safe to use as file names.

## What I learned

- Making HTTP requests and using query parameters with `requests`
- Reading JSON and working with dictionaries and lists
- Writing functions and saving data to files
- Using virtual environments and `requirements.txt`

## Author

[Pratik Davang](https://github.com/pratik-davang-dev)
