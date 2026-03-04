import pandas as pd
from reportlab.pdfgen import canvas

# Read CSV file
df = pd.read_csv(r"C:\Users\Trupti\OneDrive\Desktop\internshipTasks\Task2\sales.csv")

# Basic analysis
total_sales = df["Sales"].sum()
average_sales = df["Sales"].mean()
max_sales = df["Sales"].max()
min_sales = df["Sales"].min()

# Create PDF
c = canvas.Canvas("sales_report1.pdf")

# Add Title
c.setFont("Helvetica-Bold", 16)
c.drawString(200, 800, "Sales Report1")

# Add Analysis
c.setFont("Helvetica", 12)
c.drawString(50, 760, f"Total Sales: {total_sales}")
c.drawString(50, 740, f"Average Sales: {average_sales:.2f}")
c.drawString(50, 720, f"Maximum Sales: {max_sales}")
c.drawString(50, 700, f"Minimum Sales: {min_sales}")

# Add Table Data
y = 660
for index, row in df.iterrows():
    c.drawString(50, y, f"{row['Name']} - {row['Sales']}")
    y -= 20

c.save()

print("Simple PDF report generated successfully!")