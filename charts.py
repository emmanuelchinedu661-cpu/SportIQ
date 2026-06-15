


def add_bar_chart(workbook, worksheet, title, categories_range, values_range, position, color="#1F77B4"):
    chart = workbook.add_chart({"type": "bar"})
    sheet, row1, col1, row2, col2 = categories_range
    cat_formula = f"='{sheet}'!${chr(65+col1)}${row1+1}:${chr(65+col2)}${row2+1}"

    sheet, row1, col1, row2, col2 = values_range
    val_formula = f"='{sheet}'!${chr(65+col1)}${row1+1}:${chr(65+col2)}${row2+1}"
    chart.add_series({
        "name": title,
        "categories": cat_formula,
        "values": val_formula,
        "fill": {"color": color},
        "border": {"color": "#FFFFFF"},
    })
    chart.set_title({"name": title, "name_font": {"size": 12, "bold": True}})
    chart.set_legend({"none": True})
    chart.set_size({"width": 480, "height": 300})
    chart.set_chartarea({"border": {"none": True}, "fill": {"color": "#F8F9FA"}})
    worksheet.insert_chart(position, chart)

def add_line_chart(workbook, worksheet, title, series_list, position):
    chart = workbook.add_chart({"type": "line"})
    colors = ["#1F77B4", "#FF7F0E", "#2CA02C", "#D62728"]
    for i, series in enumerate(series_list):
        sheet, row1, col1, row2, col2 = series["categories"]
        cat_formula = f"='{sheet}'!${chr(65 + col1)}${row1 + 1}:${chr(65 + col2)}${row2 + 1}"

        sheet, row1, col1, row2, col2 = series["values"]
        val_formula = f"='{sheet}'!${chr(65 + col1)}${row1 + 1}:${chr(65 + col2)}${row2 + 1}"
        chart.add_series({
            "name": series["name"],
            "categories": cat_formula,
            "values": val_formula,
            "line": {"color": colors[i % len(colors)], "width": 2.5},
            "marker": {"type": "circle", "size": 6, "fill": {"color": colors[i % len(colors)]}},
        })
        chart.set_title({"name": title, "name_font": {"size": 12, "bold": True}})
        chart.set_size({"width": 480, "height": 300})
        chart.set_chartarea({"border": {"none": True}, "fill": {"color": "#F8F9FA"}})
        worksheet.insert_chart(position, chart)

def add_column_chart(workbook, worksheet, title, categories_range, values_range, position, color="#2CA02C"):
    chart = workbook.add_chart({"type": "column"})
    sheet, row1, col1, row2, col2 = categories_range
    cat_formula = f"='{sheet}'!${chr(65 + col1)}${row1 + 1}:${chr(65 + col2)}${row2 + 1}"

    sheet, row1, col1, row2, col2 = values_range
    val_formula = f"='{sheet}'!${chr(65 + col1)}${row1 + 1}:${chr(65 + col2)}${row2 + 1}"
    chart.add_series({
        "name": title,
        "categories": cat_formula,
        "values": val_formula,
        "fill": {"color": color},
        "border": {"color": "#FFFFFF"},
    })
    chart.set_title({"name": title, "name_font": {"size": 12, "bold": True}})
    chart.set_legend({"none": True})
    chart.set_size({"width": 480, "height": 300})
    chart.set_chartarea({"border": {"none": True}, "fill": {"color": "#F8F9FA"}})
    worksheet.insert_chart(position, chart)