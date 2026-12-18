# Pakistan's Largest E-commerce Dataset: Mini ETL Pipeline with Pandas

**Student:** YOUR NAME HERE

Mini ETL pipeline and analysis on **Pakistan's Largest E-commerce Dataset** (online orders, July 2016 to August 2018) using Pandas.

## Dataset
- **Name:** Pakistan's Largest E-commerce Dataset
- **Download:** https://www.kaggle.com/datasets/zusmani/pakistans-largest-ecommerce-dataset
- **Size:** about 106 MB, 1,048,575 rows and 26 columns in the raw file.
- The raw file is bigger than GitHub's 100 MB limit, so it is listed in `.gitignore`. **Download it and save it as `data/Pakistan_Largest_Ecommerce_Dataset.csv`** before running the notebook.

## What I cleaned and why
| # | Cleaning step | Why |
|---|---|---|
| 1 | Removed 464,051 completely empty rows and 5 empty `Unnamed` columns | They had no information (Excel export problem) |
| 2 | Renamed columns to simple `snake_case` names | Names like ` MV ` and `Working Date` are hard to use |
| 3 | Cleaned text (`strip`, `lower`) and turned `\N` and `#REF!` into real missing values | Same value must be written the same way |
| 4 | Handled missing values (filled with "unknown"/"none", dropped 11 rows with no customer) | Keep as many rows as possible, but customers are needed for customer analysis |
| 5 | Fixed data types (text to dates, floats to ints) | Needed for sorting and grouping by month |
| 6 | Checked and removed duplicates (0 real duplicates) | Avoid counting a sale twice |
| 7 | Removed impossible values (2,232 rows with price 0, 76 negative totals) and fixed 3 negative discounts | These cannot be real sales |
| 8 | Added 9 new columns (`item_revenue`, `status_group`, `is_cancelled`, `has_discount`, `payment_type`, `order_month`, `price_band`, `order_size`, `customer_tenure_days`) | Needed for the analysis |

**Rows before cleaning:** 1,048,575  
**Rows after cleaning:** 582,205

## Questions I answered
1. Which category sells the most?
2. Which payment method is used the most?
3. Which month had the highest sales?
4. What percentage of orders were cancelled, and does the payment type matter?
5. How much did sales grow from 2017 to 2018 (January to August)?
6. Do discounted items get cancelled more or less?
7. Do a few customers bring most of the revenue?

## Top 3 findings
1. **Mobiles & Tablets** bring 45.9% of all completed revenue. The top 3 categories (with Appliances and Entertainment) bring about 78%.
2. **Sales depend on sale seasons.** November 2017 had about PKR 348 million, more than any other month. Revenue for Jan-Aug 2018 was 141.5% higher than for Jan-Aug 2017.
3. **Cancellations are very high:** 34.4% of items were cancelled. COD orders were cancelled only 7.8% of the time, but online-paid orders 57.4% of the time.

## Charts
| | |
|---|---|
| ![Top categories](images/chart1_top_categories.png) | ![Payment methods](images/chart2_payment_methods.png) |
| ![Monthly revenue](images/chart3_monthly_revenue.png) | ![Cancellation by payment](images/chart4_cancellation_by_payment.png) |
| ![Discount vs cancel](images/chart5_discount_vs_cancel.png) | |

## Bonus: Dashboard
A Streamlit dashboard with filters for year, category and payment type:

![Dashboard](images/dashboard.png)

## Project folder
```
pandas-etl-project/
    etl_analysis.ipynb      notebook (Extract, Transform, Load, Analyse)
    dashboard.py            Streamlit dashboard (bonus)
    data/                   raw dataset (not uploaded, too big)
    output/                 CSV and JSON result files
    images/                 charts and dashboard screenshot
    requirements.txt
    README.md
```
Files in `output/`: `clean_data.csv` (full clean data, about 128 MB, **not uploaded to GitHub**), `clean_data_sample.csv` (20,000 random rows), `cleaning_log.csv`, `category_summary.csv`, `payment_summary.csv`, `monthly_sales.csv`, and the JSON files `final_results.json`, `category_summary.json`, `payment_summary.json`, `monthly_sales.json`.

## How to run
1. Download the dataset (link above) and save it as `data/Pakistan_Largest_Ecommerce_Dataset.csv`.
2. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
3. Open `etl_analysis.ipynb` in VS Code (or Jupyter) and choose **Run All**. This creates all files in `output/` and `images/`.
4. (Bonus) Start the dashboard:
   ```
   streamlit run dashboard.py
   ```

## Notes
- Revenue = `price x quantity` for **completed** orders (complete, received, closed, paid), in PKR. `grand_total` is not used for revenue because it repeats for every item of the same order.
- The data ends in August 2018, so growth is compared only for January to August.
