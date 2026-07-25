import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("output/cleaned_all_sales.xlsx")
#print(df)

#total sales
total_sales = df["Price"].sum()
#print("Total Sales:" ,total_sales)

#best selling ptoduct
products_selling = df.groupby("Product")["Price"].sum()
#print(products_selling)

best_product = products_selling.idxmax()
best_product_sales = products_selling.max()                         
#print("Best Selling Product:", best_product)
#print("Best Selling Product Sales:", best_product_sales)


#best salesperson
salesperson_sales = df.groupby("Salesperson")["Price"].sum()
top_salesperson = salesperson_sales.idxmax()
top_salesperson_sales = salesperson_sales.max() 

#print("Top Salesperson:", top_salesperson)
#print("Top Salesperson Sales:", top_salesperson_sales)

#monthly sales
df["Month"] = df["Sale_Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Price"].sum()
#print("Monthly Sales:")
#print(monthly_sales)

#best month
best_month = monthly_sales.idxmax()
best_month_sales = monthly_sales.max()
#print("Best Month:", best_month)
#print("Best Month Sales:", best_month_sales)   

#product quantity
product_quantity = df.groupby("Product")["Quantity"].sum()
#print("Product Quantity:",product_quantity)

#best Qunatity Product
best_quantity_product = product_quantity.idxmax()
best_quantity = product_quantity.max()

#print("best quantity product:", best_quantity_product)
#print("best_quantity", best_quantity)




summary_data = {
    "Metric": [
        "Total Sales",
        "Best Product by Revenue",
        "Best Product Revenue",
        "Top Salesperson",
        "Top Salesperson Sales",
        "Best Month",
        "Best Month Sales",
        "Best Product by Quantity",
        "Quantity Sold"
    ],
    "Value": [
        total_sales,
        best_product,
        best_product_sales,
        top_salesperson,
        top_salesperson_sales,
        str(best_month),
        best_month_sales,
        best_quantity_product,
        best_quantity
    ]
}

summary_df = pd.DataFrame(summary_data)

summary_df.to_excel(
    "output/sales_summary.xlsx",
    index=False
)

print("Excel sales summary created successfully.")

print("\nSALES SUMMARY")
print("====================")

print("Total Sales:", total_sales)
print("Best Product by Revenue:", best_product)
print("Best Product Revenue:", best_product_sales)
print("Top Salesperson:", top_salesperson)
print("Top Salesperson Sales:", top_salesperson_sales)
print("Best Month:", best_month)
print("Best Month Sales:", best_month_sales)
print("Best Product by Quantity:", best_quantity_product)
print("Quantity Sold:", best_quantity)








summary = f"""
SALES SUMMARY
====================

Total Sales: ₹{total_sales}

Best Product by Revenue: {best_product}
Best Product Revenue: ₹{best_product_sales}

Top Salesperson: {top_salesperson}
Top Salesperson Sales: ₹{top_salesperson_sales}

Best Month: {best_month}
Best Month Sales: ₹{best_month_sales}

Best Product by Quantity: {best_quantity_product}
Quantity Sold: {best_quantity}
"""

with open("output/sales_summary.txt", "w", encoding="utf-8") as file:
    file.write(summary)

print("Sales summary report created successfully.")
      
      
plt.figure(figsize=(8, 5))

monthly_sales.plot(kind="bar")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales Amount")

plt.tight_layout()

plt.savefig("output/monthly_sales.png")

plt.show()



product_sales = df.groupby("Product")["Price"].sum()

product_sales.plot(kind="bar")

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales Amount")

plt.tight_layout()

plt.savefig("output/product_sales.png")

plt.show()

salesperson_sales = df.groupby("Salesperson")["Price"].sum()

salesperson_sales.plot(kind="bar")

plt.title("Sales by Salesperson")
plt.xlabel("Salesperson")
plt.ylabel("Sales Amount")

plt.tight_layout()

plt.savefig("output/salesperson_sales.png")

plt.show()

fig, axes = plt.subplots(3, 1, figsize=(10, 15))

# 1. Monthly Sales
monthly_sales.plot(kind="bar", ax=axes[0])
axes[0].set_title("Monthly Sales")
axes[0].set_xlabel("Month")
axes[0].set_ylabel("Sales Amount")

# 2. Product Sales
product_sales.plot(kind="bar", ax=axes[1])
axes[1].set_title("Sales by Product")
axes[1].set_xlabel("Product")
axes[1].set_ylabel("Sales Amount")

# 3. Salesperson Sales
salesperson_sales.plot(kind="bar", ax=axes[2])
axes[2].set_title("Sales by Salesperson")
axes[2].set_xlabel("Salesperson")
axes[2].set_ylabel("Sales Amount")

plt.tight_layout()

plt.savefig(
    "output/sales_dashboard.png",
    dpi=300
)

plt.show()


insights = f"""
BUSINESS INSIGHTS
====================

1. Total sales generated were ₹{total_sales:,}.

2. The best-performing product by revenue was
   {best_product}, generating ₹{best_product_sales:,}.

3. The top salesperson was
   {top_salesperson}, generating ₹{top_salesperson_sales:,}.

4. The strongest sales month was
   {best_month}, with sales of ₹{best_month_sales:,}.

5. The product sold in the highest quantity was
   {best_quantity_product}, with {best_quantity} units sold.
"""

print(insights)

with open(
    "output/business_insights.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(insights)

print("Business insights report created successfully.")

