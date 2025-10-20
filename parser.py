import pandas as pd


def open_file(file_name):
    
    all_sheets = pd.read_excel(file_name, sheet_name=None)



    # -----------------------------EXAMINE SHEET-------------------------------
    examine_sheet = all_sheets['ExamineFraud'].iloc[:, [0, 1, 2, 3, 4]]

    examine_sheet.columns = examine_sheet.iloc[0]
    examine_sheet = examine_sheet.iloc[1:].reset_index(drop=True)

    examine_sheet['Date'] = pd.to_datetime(examine_sheet['Date'].astype(str).str[:10], errors='coerce')

    # -----------------------------END EXAMINE SHEET---------------------------

    # -----------------------------MANHATTAN SHEET-----------------------------
    manhattan_sheet = all_sheets['Manhattan'].iloc[:, [0,1,2,3,4,5,6,7]]

    manhattan_sheet.columns = manhattan_sheet.iloc[0]
    manhattan_sheet = manhattan_sheet.iloc[1:].reset_index(drop=True)
    manhattan_sheet['Date'] = pd.to_datetime(manhattan_sheet['Date'].astype(str).str[:10], errors='coerce')

    # -----------------------------END MANHATTAN SHEET-------------------------

    # -----------------------------BRONX SHEET-----------------------------
    bronx_sheet = all_sheets['Bronx'].iloc[:, [0,1,2,3,4,5,7,8,9,11,12,13,14]]

    bronx_sheet.columns = bronx_sheet.iloc[0]
    bronx_sheet = bronx_sheet.iloc[1:].reset_index(drop=True)
    bronx_sheet['Date'] = pd.to_datetime(bronx_sheet['Date'].astype(str).str[:10], errors='coerce')

    # print(bronx_sheet.head(5))
    # -----------------------------END BRONX SHEET-------------------------


    # -----------------------------BROOKLYN SHEET-----------------------------
    brooklyn_sheet = all_sheets['Brooklyn'].iloc[:, [0,1,2,3,4,5,6,7,9,10,11]]

    brooklyn_sheet.columns = brooklyn_sheet.iloc[0]
    brooklyn_sheet = brooklyn_sheet.iloc[1:].reset_index(drop=True)
    brooklyn_sheet['Date'] = pd.to_datetime(brooklyn_sheet['Date'].astype(str).str[:10], errors='coerce')

    # print(brooklyn_sheet.head(5))
    # -----------------------------END BROOKLYN SHEET-------------------------


    # -----------------------------QUEENS SHEET-----------------------------
    queens_sheet = all_sheets['Queens'].iloc[:, [0,1,2,3,4,5,7,9,11,12,13]]

    queens_sheet.columns = queens_sheet.iloc[0]
    queens_sheet = queens_sheet.iloc[1:].reset_index(drop=True)
    queens_sheet['Date'] = pd.to_datetime(queens_sheet['Date'].astype(str).str[:10], errors='coerce')

    # print(queens_sheet.head(5))
    # -----------------------------END QUEENS SHEET-------------------------


    return examine_sheet

