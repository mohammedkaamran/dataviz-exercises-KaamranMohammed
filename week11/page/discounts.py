
import streamlit as st
from utils import load_data

df = load_data()

st.title('How do discounts affect profit?')

# Separate discounted and full-price sales
discounted = df[df['discount'] > 0]
full_price = df[df['discount'] == 0]

# Share of sales made with a discount
total_sales = df['sales'].sum()
discount_sales = discounted['sales'].sum()
sales_share = discount_sales / total_sales

# Profit margins
discount_margin = discounted['profit'].sum() / discounted['sales'].sum()
full_margin = full_price['profit'].sum() / full_price['sales'].sum()

# Difference in percentage points
margin_gap = (discount_margin - full_margin) * 100

# Count loss-making order lines
loss_lines = (df['profit'] < 0).sum()

# Three KPI cards
c1, c2, c3 = st.columns(3)

c1.metric(
    'Share of sales discounted',
    f'{sales_share:.1%}',
    border=True
)

c2.metric(
    'Margin on discounted lines',
    f'{discount_margin:.1%}',
    f'{margin_gap:+.1f} pts vs full-price',
    border=True
)

c3.metric(
    'Loss-making order lines',
    f'{loss_lines:,}',
    border=True
)

