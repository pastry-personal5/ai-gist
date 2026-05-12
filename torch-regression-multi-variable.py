import os

from loguru import logger

import torch
import torch.nn.functional as F
import torch.optim as optim
import gspread
import pandas as pd
from google.oauth2.service_account import Credentials


def trim_percent_postfix_if_needed(value):
    if isinstance(value, str) and value.endswith('%'):
        return value[:-1]
    return value

def authenticate_google_sheets(credentials_path: str, scopes: list):
    creds = Credentials.from_service_account_file(credentials_path, scopes=scopes)
    return gspread.authorize(creds)

def fetch_sheet_data(client, sheet_key: str):
    spreadsheet = client.open_by_key(sheet_key)
    sheet = spreadsheet.sheet1
    return sheet.get_all_values()

def process_sheet_data(sheet_data, row_start: int, row_end: int, column_0: int, column_1: int, column_2: int):
    stock_change_0 = []
    stock_change_1 = []
    stock_change_2 = []

    for i in range(row_start, row_end + 1):
        try:
            cell_value_0 = trim_percent_postfix_if_needed(sheet_data[i][column_0 - 1])
            cell_value_1 = trim_percent_postfix_if_needed(sheet_data[i][column_1 - 1])
            cell_value_2 = trim_percent_postfix_if_needed(sheet_data[i][column_2 - 1])
            stock_change_0.append(float(cell_value_0))
            stock_change_1.append(float(cell_value_1))
            stock_change_2.append(float(cell_value_2))
            logger.info(f"Processed row {i}: {cell_value_0}, {cell_value_1}, {cell_value_2}")
        except (ValueError, IndexError, TypeError) as e:
            logger.warning(f"Skipping row {i} due to error: {e}")

    return stock_change_0, stock_change_1, stock_change_2

def get_data_from_google_sheet(credentials_path: str, sheet_key: str, row_start: int, row_end: int, column_0: int, column_1: int, column_2: int):
    # Define the scope and authenticate
    scope = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]
    client = authenticate_google_sheets(credentials_path, scope)

    # Fetch and process data
    sheet_data = fetch_sheet_data(client, sheet_key)
    return process_sheet_data(sheet_data, row_start, row_end, column_0, column_1, column_2)

def main():
    # Parameters
    credentials_path = os.getenv("GOOGLE_CREDENTIALS", "credentials.json")
    sheet_key = os.getenv("SHEET_KEY", "1OU6ptT5qlqTMIAM3beze0TThR5ddyMo9e5YpTkFaJS0")
    row_start, row_end = 44, 61
    column_0, column_1, column_2 = 4, 8, 11

    # Fetch data
    stock_change_0, stock_change_1, stock_change_2 = get_data_from_google_sheet(
        credentials_path, sheet_key, row_start, row_end, column_0, column_1, column_2
    )

    # Perform regression
    do_simple_linear_regression(stock_change_0, stock_change_1, stock_change_2)

def do_simple_linear_regression(stock_change_0: list, stock_change_1: list, stock_change_2: list):
    # Data.
    x1_train = torch.FloatTensor(stock_change_0)
    x2_train = torch.FloatTensor(stock_change_2)
    y_train = torch.FloatTensor(stock_change_1)

    # Initialze the model.
    W1 = torch.zeros(1, requires_grad=True)
    W2 = torch.zeros(1, requires_grad=True)
    b = torch.zeros(1, requires_grad=True)
    # optimizer 설정
    optimizer = optim.SGD([W1, W2, b], lr=0.005)
    nb_epochs = 2000 # 원하는만큼 경사 하강법을 반복
    for epoch in range(nb_epochs + 1):

        # Calculate H(x)
        hypothesis = x1_train * W1 + x2_train * W2  + b


        # cost = torch.mean(torch.abs(hypothesis - y_train))
        # MSE
        cost = torch.mean((hypothesis - y_train) ** 2)

        # Using cost, calculate H(x)
        optimizer.zero_grad()
        cost.backward()
        optimizer.step()

        # Logging every 100 epochs
        if epoch % 100 == 0:
            print('Epoch {:4d}/{} W1: {:.3f}, W2: {:.3f}, b: {:.3f} Cost: {:.6f}'.format(
                epoch, nb_epochs, W1.item(), W2.item(), b.item(), cost.item()
            ))

if __name__ == "__main__":
    main()
