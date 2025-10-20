import parser
import charts_generator
import gui_manager as ui

import sys
import pandas as pd
import plotly.graph_objects as go


def main():

    print(sys.executable)
    examine_sheet = parser.open_file('report.xlsm')

    # ui.gui_main()



    # NEEDS TO BE DEVELOPED TO TAKE INPUT FROM TINKER(LAST TASK)
    user_input = "2025-07-31"
    target_date = pd.to_datetime(user_input)

    start_date = target_date - pd.Timedelta(days=30)
    end_date = target_date

    # filter date range
    date_filter = (examine_sheet['Date'] >= start_date) & (examine_sheet['Date'] <= end_date)

    # keep only numeric "starting workflow" entries
    numeric_filter = pd.to_numeric(examine_sheet['Starting Workflow'], errors='coerce').notna()

    examine_filtered = examine_sheet[date_filter & numeric_filter]

    # produce chart
    examine_chart = charts_generator.examine_chart_gen(examine_filtered)

    # show chart
    examine_chart.show()



if __name__ == "__main__":
    main()