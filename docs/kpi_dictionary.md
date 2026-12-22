# BizInsight AI — KPI Dictionary

## Business Objective
Enable business managers and analysts to monitor
business performance using validated retail data.

## KPI Definitions

| KPI | Formula | Required Fields |
|---|---|---|
| Total Revenue | SUM(revenue) | revenue |
| Total Profit | SUM(profit) | profit |
| Profit Margin | Total Profit / Total Revenue * 100 | revenue, profit |
| Total Orders | COUNT DISTINCT(order_id) | order_id |
| Average Order Value | Total Revenue / Total Orders | revenue, order_id |
| Units Sold | SUM(quantity) | quantity |

## Business Rules

- Calculate KPIs only from validated data.
- Respect all active dashboard filters.
- Display unavailable metrics as N/A.
- Prevent division-by-zero errors.
- Count distinct order IDs, not rows.
- Include negative revenue in net revenue.
- Do not silently remove duplicate records.
- Calculate metrics using Python, not an LLM.
- Handle empty filtered datasets gracefully.

## Analytical Dimensions

- Order Date
- Region
- Category
- Product

## Reference Test Dataset

- Total Revenue: 107000
- Total Profit: 18000
- Profit Margin: 16.82%
- Total Orders: 5
- Average Order Value: 21400
- Units Sold: 7

## Data Granularity

The application supports transaction or order-line
level data. An order may contain multiple line items.
Order-based metrics use distinct order IDs.

## Known Limitations

- Currency conversion is outside the MVP scope.
- Revenue is assumed to use a consistent currency.
- Duplicate records require business review.
- Metrics depend on available validated fields.
