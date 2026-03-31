# AI-Gist

## Overview
AI-Gist is a Python-based application designed to fetch data from Google Sheets, process it, and perform simple linear regression using PyTorch. The application is modular, leveraging libraries like `gspread`, `pandas`, and `torch` for data handling and machine learning tasks.

## Features
- **Google Sheets Integration**: Fetch data directly from Google Sheets using the Google API.
- **Data Processing**: Clean and preprocess data for analysis.
- **Linear Regression**: Perform simple linear regression using PyTorch.
- **Logging**: Detailed logging using the `loguru` library.

## Prerequisites
- Python 3.8 or higher
- Google Cloud Service Account credentials
- Access to the Google Sheet with the required data

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd ai-gist
   ```
2. Install dependencies using `uv`:
   ```bash
   uv install
   ```

## Usage
1. Set up environment variables:
   - `GOOGLE_CREDENTIALS`: Path to your Google Cloud Service Account credentials JSON file.
   - `SHEET_KEY`: The key of the Google Sheet to fetch data from.

2. Run the application:
   ```bash
   uv run main.py
   ```

## Configuration
The following parameters can be adjusted in the `main.py` file:
- `row_start` and `row_end`: Define the range of rows to process.
- `column_0` and `column_1`: Define the columns to fetch data from.

## Logging
Logs are managed using the `loguru` library. By default, logs are printed to the console. You can configure log files or other handlers in the `main.py` file.

## License
This project is licensed under the MIT License. See the LICENSE file for details.
