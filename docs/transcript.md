# Cleaning and summarising order data (local stand-in + local checks)

_Local chat app (`chat.py`) on **qwen2.5:3b** via Ollama, 2026-12-03. A local chat app on my own Ollama model stands in for the vendor product named in the title. Every prompt, name and dataset here is mine and fictional; the vendor connectors, schedules and live web search are not reproduced, so this is a partial run._


## Cleaning rules

**You:**

```text
I have a CSV of 190 made-up online orders from a tea shop with columns order_id, date, product, qty, unit_price. Some dates are text like 'Mar 3', some product names differ ('Earl grey', 'earl Grey'), and there are duplicate order ids. Write cleaning rules and a Sales column formula (qty x unit_price) for a spreadsheet.
```

**Assistant** (55s):

To clean the CSV data and create a formula for the Sales column in a spreadsheet, we'll follow these steps:

### Cleaning Rules

1. **Date Conversion**:
   - Convert the date column from text to a date format. If the date is in text format (e.g., 'Mar 3'), you can use the `DATE` function to convert it. For example, if the date is in cell `A2`, you can use `=DATE(LEFT(A2, 3), RIGHT(A2, 3), 1)` to convert it. This assumes the month is in the first 3 characters and the day in the last 3 characters. Adjust the formula as needed based on your specific format.

2. **Case Normalization**:
   - Convert all product names to lowercase to standardize them. You can use the `LOWER` function. If the product name is in cell `C2`, use `=LOWER(C2)`.

3. **Duplicate Order IDs**:
   - Remove or handle duplicate order IDs. You can use a helper column to track duplicates. For example, in a new column `D`, you can use `=IF(COUNTIF($C$2:C2, C2) > 1, "Duplicate", "")`. Then, you can remove the rows with duplicates.

4. **Consolidate Product Names**:
   - Combine different variations of the same product name into a single row. You can use a helper column to track unique product names. For example, in a new column `E`, you can use `=IF(COUNTIF($C$2:C2, C2) > 1, "", C2)` to identify unique products. Then, you can consolidate the product names using a pivot table or a helper function.

### Sales Column Formula

Once you have cleaned the data, you can create a formula for the `Sales` column (assuming the formula is in column `F` and the corresponding data is in columns `C` and `D`):

```excel
=qty * unit_price
```

### Example Formula in Excel

Assuming:
- `C2` contains the product name.
- `D2` contains the unit price.
- `E2` contains the quantity.

The formula in `F2` would be:

```excel
=E2 * D2
```

### Example in a Pivot Table

If you want to calculate the total sales for each product, you can use a pivot table:

1. Select your data range.
2. Go to the `Insert` tab and select `PivotTable`.
3. In the `Create PivotTable` dialog, ensure the data range is correct and choose where to place the pivot table (new worksheet or existing worksheet).
4. Drag `Product` to the `Rows` area.
5. Drag `Sales` (or `=E2 * D2` if you have the formula in the `Sales` column) to the `Values` area.
6. Ensure the `Sales` field is set to `Sum`.

### Summary

- **Cleaning Rules**: Convert dates, normalize case of product names, handle duplicates, and


## Sorting products into groups

**You:**

```text
Give a single spreadsheet formula that puts each product into Black, Green, Herbal or Gift based on its name, for these products: Earl Grey, Breakfast Blend, Sencha, Jasmine Pearls, Chamomile, Peppermint, Gift Box Small, Gift Box Large.
```

**Assistant** (39s):

To categorize the products into categories like Black, Green, Herbal, and Gift based on their names in a single spreadsheet formula, you can use the `IF` function in combination with `SEARCH` to check for specific keywords. Here’s how you can do it:

1. Assume your product names are in column `A` starting from row 2 (assuming row 1 is the header).
2. In column `B` (next to the product names), you can use the following formula to categorize the products:

```excel
=IF(SEARCH("Earl Grey", A2) > 0, "Black", 
IF(SEARCH("Breakfast Blend", A2) > 0, "Black", 
IF(SEARCH("Sencha", A2) > 0, "Green", 
IF(SEARCH("Jasmine Pearls", A2) > 0, "Herbal", 
IF(SEARCH("Chamomile", A2) > 0, "Herbal", 
IF(SEARCH("Peppermint", A2) > 0, "Black", 
IF(SEARCH("Gift Box Small", A2) > 0, "Gift", 
IF(SEARCH("Gift Box Large", A2) > 0, "Gift", 
"Other"))))))))
```

This formula checks for each product name and returns the corresponding category. If the product name does not match any of the specified keywords, it will return "Other".

### Explanation:
- `SEARCH("Keyword", A2) > 0` checks if the keyword is present in the product name.
- The `IF` statements chain together to check for each product name in sequence.
- If a product name is found, the corresponding category is returned. If none of the keywords match, it returns "Other".

### Example:
- If `A2` contains "Earl Grey", the formula will return "Black".
- If `A2` contains "Sencha", the formula will return "Green".
- If `A2` contains "Gift Box Small", the formula will return "Gift".

You can copy this formula down to fill the rest of the rows in column `B` with the appropriate categories.


## Analysis

**You:**

```text
Suggest three charts and a four-sentence summary I could put on a Summary tab, assuming sales rise from March to May and Gift boxes spike in May.
```

**Assistant** (20s):

Certainly! Here are three charts that can help summarize the sales trend from March to May, along with a four-sentence summary that captures the key insights.

### Three Charts:
1. **Sales Trend Chart**: This chart should show the total sales over time, with a clear increase from March to May. You can use a line chart or a column chart to visualize the monthly sales data.

2. **Product Sales Breakdown Chart**: This chart should break down the sales by product category, with a focus on the increase in Gift boxes sales in May. You can use a bar chart or a stacked bar chart to show the breakdown of sales by product category and time.

3. **Gift Box Sales Chart**: This chart should specifically highlight the spike in Gift box sales in May. You can use a line chart or a column chart to show the monthly sales of Gift boxes.

### Summary:
In March, sales started steadily, but by May, there was a significant rise in overall sales, driven by a substantial spike in Gift box sales. The breakdown of product categories showed a strong performance from Gift boxes, which saw a substantial increase in May. This trend indicates that the May promotion or marketing efforts for Gift boxes were highly effective, contributing significantly to the overall sales growth.


## New month

**You:**

```text
A June batch of orders arrives. List the steps to append it and refresh every tab without breaking formulas.
```

**Assistant** (49s):

To append a new batch of orders from June and refresh all tabs without breaking existing formulas, follow these steps. This assumes you are using a spreadsheet application like Microsoft Excel or Google Sheets.

### Steps to Append June Orders and Refresh Tabs:

1. **Prepare the June Data**:
   - Ensure the June data is in a clean and organized format. It should have the same columns as your existing orders (order_id, date, product, qty, unit_price).

2. **Append June Data to Existing Data**:
   - Insert a new sheet for the June orders if you don't already have one.
   - Copy the June data into the new sheet.
   - Use the `APPEND` function (if using Google Sheets) or the `VLOOKUP` function (if using Excel) to append the June data to your existing orders data. Here’s an example using Google Sheets:

     ```excel
     =QUERY(ARRAYFORMULA({A2:A; J2:J}), "where Col1 is not null")
     ```

     This formula combines the existing orders data with the June data and removes any duplicates.

   - Ensure the date format is consistent. If the June dates are in text format, convert them to a date format using the `DATE` function.

3. **Refresh All Tabs**:
   - Ensure all sheets are refreshed to reflect the latest data. In Google Sheets, you can use the `Refresh All` button in the toolbar.
   - In Excel, you can use the `Refresh All` button in the Data tab or manually refresh each sheet.

4. **Handling Formulas**:
   - **Date and Product Names**: Make sure any formulas that rely on dates and product names are correctly handling the new data. The cleaning rules you applied earlier should still be in place.
   - **Sales Column**: Ensure the `Sales` column formula (e.g., `=qty * unit_price`) is correctly referencing the new data.

5. **Check for Duplicates**:
   - If there are any duplicate order IDs, ensure they are handled correctly. You can use the `IF` function to identify and handle duplicates as needed.

6. **Summary Tab**:
   - Update the summary tab to reflect the new June data. Ensure the charts and formulas are recalculated to show the latest data.

### Four-Sentence Summary:
- The June orders were appended to the existing orders data, ensuring a consistent and accurate representation of sales trends.
- The data was refreshed across all sheets to reflect the latest information, maintaining the integrity of the formulas and charts.
- The summary tab was updated to show the new June data, providing a comprehensive overview of the sales performance from March to June.
- The key insights from the data, including the rise in sales and the spike in Gift box sales, were clearly communicated through the charts and summary text.
