
import matplotlib.pyplot as plt

categories = ["Food", "Travel", "Shopping", "Bills"]
amounts = [200, 100, 500, 300]

plt.pie(
    amounts,
    labels=categories,
    autopct="%1.1f%%"
)

plt.title("My Spending by Category")
plt.show()
