
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import csv
from datetime import date, datetime

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from category_budget import (
    load_category_budgets,
    save_category_budgets,
    get_category_budget_status,
)

from budget_manager import (
    load_budget,
    save_budget,
    calculate_budget_status,
)

FILE_NAME = "expenses.json"



# -------------------- THEME SETTINGS --------------------

THEMES = {
    "light": {
        "bg": "#F4F7FB",
        "surface": "#FFFFFF",
        "fg": "#1F2937",
        "muted": "#64748B",
        "accent": "#2563EB",
        "accent_active": "#1D4ED8",
        "border": "#DCE3ED",
        "input_bg": "#FFFFFF",
        "table_alt": "#F1F5F9",
        "card_accents": [
    "#3B82F6",
    "#22C55E",
    "#8B5CF6",
    "#F59E0B"
],
    },
    "dark": {
        "bg": "#111827",
        "surface": "#1F2937",
        "fg": "#F9FAFB",
        "muted": "#9CA3AF",
        "accent": "#3B82F6",
        "accent_active": "#2563EB",
        "border": "#374151",
        "input_bg": "#273449",
        "table_alt": "#263449",
        "card_accents": [
    "#3B82F6",
    "#22C55E",
    "#8B5CF6",
    "#F59E0B"
],
    },
}

current_theme = "light"


# -------------------- SAVE THEME PREFERENCE --------------------

THEME_FILE = "theme_settings.json"


def load_theme():
    try:
        with open(THEME_FILE, "r") as file:
            settings = json.load(file)

        saved_theme = settings.get("theme", "light")

        if saved_theme in THEMES:
            return saved_theme

    except (FileNotFoundError, json.JSONDecodeError):
        pass

    return "light"


def save_theme():
    with open(THEME_FILE, "w") as file:
        json.dump({"theme": current_theme}, file, indent=4)


current_theme = load_theme()

# -------------------- SAVE THEME PREFERENCE --------------------

THEME_FILE = "theme_settings.json"


def load_theme():
    try:
        with open(THEME_FILE, "r") as file:
            settings = json.load(file)

        saved_theme = settings.get("theme", "light")

        if saved_theme in THEMES:
            return saved_theme

    except (FileNotFoundError, json.JSONDecodeError):
        pass

    return "light"


def save_theme():
    with open(THEME_FILE, "w") as file:
        json.dump({"theme": current_theme}, file, indent=4)


current_theme = load_theme()

# -------------------- SAVE THEME PREFERENCE --------------------

THEME_FILE = "theme_settings.json"


def load_theme():
    try:
        with open(THEME_FILE, "r") as file:
            settings = json.load(file)

        saved_theme = settings.get("theme", "light")

        if saved_theme in THEMES:
            return saved_theme

    except (FileNotFoundError, json.JSONDecodeError):
        pass

    return "light"


def save_theme():
    with open(THEME_FILE, "w") as file:
        json.dump({"theme": current_theme}, file, indent=4)


current_theme = load_theme()

# -------------------- SAVE THEME PREFERENCE --------------------

THEME_FILE = "theme_settings.json"


def load_theme():
    try:
        with open(THEME_FILE, "r") as file:
            settings = json.load(file)

        saved_theme = settings.get("theme", "light")

        if saved_theme in THEMES:
            return saved_theme

    except (FileNotFoundError, json.JSONDecodeError):
        pass

    return "light"


def save_theme():
    with open(THEME_FILE, "w") as file:
        json.dump({"theme": current_theme}, file, indent=4)


current_theme = load_theme()

# -------------------- SAVE THEME PREFERENCE --------------------

THEME_FILE = "theme_settings.json"


def load_theme():
    try:
        with open(THEME_FILE, "r") as file:
            settings = json.load(file)

        saved_theme = settings.get("theme", "light")

        if saved_theme in THEMES:
            return saved_theme

    except (FileNotFoundError, json.JSONDecodeError):
        pass

    return "light"


def save_theme():
    with open(THEME_FILE, "w") as file:
        json.dump({"theme": current_theme}, file, indent=4)


current_theme = load_theme()

# -------------------- SAVE THEME PREFERENCE --------------------

THEME_FILE = "theme_settings.json"


def load_theme():
    try:
        with open(THEME_FILE, "r") as file:
            settings = json.load(file)

        saved_theme = settings.get("theme", "light")

        if saved_theme in THEMES:
            return saved_theme

    except (FileNotFoundError, json.JSONDecodeError):
        pass

    return "light"


def save_theme():
    with open(THEME_FILE, "w") as file:
        json.dump({"theme": current_theme}, file, indent=4)


current_theme = load_theme()





CATEGORIES = [
    "Food", "Transport", "Shopping", "Education",
    "Bills", "Entertainment", "Health", "Other"
]


# -------------------- FILE FUNCTIONS --------------------

def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            return []

        changed = False

        for item in data:
            if "date" not in item:
                item["date"] = date.today().isoformat()
                changed = True

        if changed:
            save_expenses(data)

        return data

    except (OSError, ValueError, TypeError) as error:
        messagebox.showwarning(
            "File Warning",
            f"Could not read expenses.json:\n{error}"
        )
        return []


def save_expenses(data):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def valid_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False




# -------------------- APPLY THEME --------------------

def apply_theme():
    colors = THEMES[current_theme]

    root.configure(bg=colors["bg"])

    style = ttk.Style(root)
    style.theme_use("clam")

    # General widget styles
    style.configure(
        ".",
        background=colors["bg"],
        foreground=colors["fg"],
        font=("Arial", 10)
    )

    # Frames and labels
    style.configure(
        "TFrame",
        background=colors["bg"]
    )

    style.configure(
        "TLabel",
        background=colors["bg"],
        foreground=colors["fg"]
    )

    # Buttons
    style.configure(
        "TButton",
        background=colors["accent"],
        foreground="#FFFFFF",
        padding=(10, 6),
        borderwidth=0
    )

    style.map(
        "TButton",
        background=[
            ("active", colors["accent_active"]),
            ("pressed", colors["accent_active"])
        ],
        foreground=[("disabled", colors["muted"])]
    )

    # Input fields
    style.configure(
        "TEntry",
        fieldbackground=colors["input_bg"],
        foreground=colors["fg"],
        insertcolor=colors["fg"]
    )

    style.configure(
        "TCombobox",
        fieldbackground=colors["input_bg"],
        foreground=colors["fg"],
        background=colors["surface"]
    )

    # Tabs
    style.configure(
        "TNotebook",
        background=colors["bg"],
        borderwidth=0
    )

    style.configure(
        "TNotebook.Tab",
        background=colors["surface"],
        foreground=colors["fg"],
        padding=(14, 8)
    )

    style.map(
        "TNotebook.Tab",
        background=[
            ("selected", colors["accent"])
        ],
        foreground=[
            ("selected", "#FFFFFF")
        ]
    )

    # Expense table
    style.configure(
        "Treeview",
        background=colors["surface"],
        foreground=colors["fg"],
        fieldbackground=colors["surface"],
        rowheight=28
    )

    style.configure(
        "Treeview.Heading",
        background=colors["bg"],
        foreground=colors["fg"],
        font=("Arial", 10, "bold")
    )

    style.map(
        "Treeview",
        background=[("selected", colors["accent"])],
        foreground=[("selected", "#FFFFFF")]
    )


    # Professional dashboard card styling
    style.configure(
        "DashboardCard.TLabelframe",
        background=colors["surface"],
        foreground=colors["fg"],
        bordercolor=colors["border"],
        borderwidth=1,
        relief="solid"
    )

    style.configure(
        "DashboardCard.TLabelframe.Label",
        background=colors["surface"],
        foreground=colors["accent"],
        font=("Arial", 11, "bold")
    )

    style.configure(
        "DashboardValue.TLabel",
        background=colors["surface"],
        foreground=colors["fg"],
        font=("Arial", 20, "bold")
    )



    # Individual dashboard card accent styles
    for index, accent_color in enumerate(colors["card_accents"]):

        card_style = f"DashboardCard{index}.TLabelframe"
        label_style = f"DashboardCard{index}.TLabelframe.Label"

        style.configure(
            card_style,
            background=colors["surface"],
            foreground=colors["fg"],
            bordercolor=accent_color,
            borderwidth=2,
            relief="solid"
        )

        style.configure(
            label_style,
            background=colors["surface"],
            foreground=accent_color,
            font=("Arial", 11, "bold")
        )





# -------------------- TOGGLE THEME --------------------


# -------------------- TOGGLE THEME --------------------

def toggle_theme():
    global current_theme

    if current_theme == "light":
        current_theme = "dark"
    else:
        current_theme = "light"

    apply_theme()
    save_theme()

    if current_theme == "dark":
        theme_button.config(text="☀️ Light Mode")
    else:
        theme_button.config(text="🌙 Dark Mode")

       
# -------------------- SAVE THEME PREFERENCE --------------------

THEME_FILE = "theme_settings.json"


def load_theme():
    try:
        with open(THEME_FILE, "r") as file:
            settings = json.load(file)

        saved_theme = settings.get("theme", "light")

        if saved_theme in THEMES:
            return saved_theme

    except (FileNotFoundError, json.JSONDecodeError):
        pass

    return "light"


def save_theme():
    with open(THEME_FILE, "w") as file:
        json.dump({"theme": current_theme}, file, indent=4)


current_theme = load_theme()

# -------------------- SAVE THEME PREFERENCE --------------------

THEME_FILE = "theme_settings.json"


def load_theme():
    try:
        with open(THEME_FILE, "r") as file:
            settings = json.load(file)

        saved_theme = settings.get("theme", "light")

        if saved_theme in THEMES:
            return saved_theme

    except (FileNotFoundError, json.JSONDecodeError):
        pass

    return "light"


def save_theme():
    with open(THEME_FILE, "w") as file:
        json.dump({"theme": current_theme}, file, indent=4)


current_theme = load_theme()











# -------------------- MAIN WINDOW --------------------

root = tk.Tk()
root.title("Personal Expense Tracker")
root.geometry("1000x800")
root.minsize(800, 650)


apply_theme()

expenses = load_expenses()
monthly_budget = load_budget()
category_budgets = load_category_budgets()
selected_index = None



# Dark Mode / Light Mode button
theme_button = ttk.Button(
    root,
    text="🌙 Dark Mode",
    command=toggle_theme
)
theme_button.pack(anchor="ne", padx=10, pady=5)





notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

expense_tab = ttk.Frame(notebook, padding=10)
report_tab = ttk.Frame(notebook, padding=10)
budget_tab = ttk.Frame(notebook, padding=10)

dashboard_tab = ttk.Frame(notebook, padding=10)
notebook.add(dashboard_tab, text="Dashboard")
notebook.add(expense_tab, text="Expenses")
notebook.add(report_tab, text="Reports")
notebook.add(budget_tab, text="Budget")

# -------------------- DASHBOARD STATISTICS --------------------

dashboard_heading = ttk.Label(
    dashboard_tab,
    text="Personal Expense Dashboard",
    style="DashboardHeading.TLabel"
)
dashboard_heading.pack(pady=15)

dashboard_cards = ttk.Frame(dashboard_tab)
dashboard_cards.pack(fill="x", padx=10, pady=10)





def create_dashboard_card(parent, title):
    card_indexes = {
        "Total Spending": 0,
        "Number of Expenses": 1,
        "Average Expense": 2,
        "Highest Expense": 3
    }

    card_index = card_indexes.get(title, 0)

    card = ttk.LabelFrame(
        parent,
        text=title,
        padding=20,
        style=f"DashboardCard{card_index}.TLabelframe"
    )

    value_label = ttk.Label(
        card,
        text="₹0.00",
        style="DashboardValue.TLabel"
    )

    value_label.pack(pady=12)

    return card, value_label


# ---------------- DASHBOARD BUTTON ----------------





def get_category_ranking(expenses):
    category_totals = {}

    for item in expenses:
        category = item.get("category", "Other")
        amount = float(item.get("amount", 0))

        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

    return sorted(
        category_totals.items(),
        key=lambda item: item[1],
        reverse=True
    )


def show_category_ranking():
    ranked_categories = get_category_ranking(expenses)

    if not ranked_categories:
        messagebox.showinfo(
            "Category Ranking",
            "No expenses available."
        )
        return

    report = "CATEGORY SPENDING RANKING\n\n"

    for index, (category, amount) in enumerate(
        ranked_categories, start=1
    ):
        report += f"{index}. {category} - ₹{amount:.2f}\n"

    messagebox.showinfo("Category Ranking", report)



ttk.Button(
    dashboard_tab,
    text="View Category Ranking",
    command=show_category_ranking
).pack(pady=10)



dashboard_cards.columnconfigure(0, weight=1)
dashboard_cards.columnconfigure(1, weight=1)
dashboard_cards.rowconfigure(0, weight=1)
dashboard_cards.rowconfigure(1, weight=1)


def refresh_dashboard():
    total = sum(
        float(item.get("amount", 0))
        for item in expenses
    )

    count = len(expenses)

    average = total / count if count > 0 else 0

    highest = max(
        (
            float(item.get("amount", 0))
            for item in expenses
        ),
        default=0
    )

    total_value.config(text=f"₹{total:.2f}")
    count_value.config(text=str(count))
    average_value.config(text=f"₹{average:.2f}")
    highest_value.config(text=f"₹{highest:.2f}")

# -------------------- END DASHBOARD STATISTICS --------------------

# -------------------- EXPENSE TAB --------------------


# -------------------- EXPENSE TAB --------------------

# -------------------- EXPENSE TAB --------------------

form = ttk.LabelFrame(
    expense_tab, text="Expense Details", padding=10
)
form.pack(fill="x", pady=5)

ttk.Label(form, text="Title:").grid(
    row=0, column=0, padx=5, pady=5, sticky="w"
)
title_entry = ttk.Entry(form, width=24)
title_entry.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(form, text="Amount (₹):").grid(
    row=0, column=2, padx=5, pady=5, sticky="w"
)
amount_entry = ttk.Entry(form, width=18)
amount_entry.grid(row=0, column=3, padx=5, pady=5)

ttk.Label(form, text="Category:").grid(
    row=1, column=0, padx=5, pady=5, sticky="w"
)
category_box = ttk.Combobox(
    form, values=CATEGORIES, state="readonly", width=21
)
category_box.grid(row=1, column=1, padx=5, pady=5)
category_box.set("Food")

ttk.Label(form, text="Date (YYYY-MM-DD):").grid(
    row=1, column=2, padx=5, pady=5, sticky="w"
)
date_entry = ttk.Entry(form, width=18)
date_entry.grid(row=1, column=3, padx=5, pady=5)
date_entry.insert(0, date.today().isoformat())

button_frame = ttk.Frame(expense_tab)
button_frame.pack(fill="x", pady=8)

filter_frame = ttk.LabelFrame(
    expense_tab, text="Search and Filter", padding=10
)
filter_frame.pack(fill="x", pady=5)

ttk.Label(filter_frame, text="Search title:").grid(
    row=0, column=0, padx=5
)
search_entry = ttk.Entry(filter_frame, width=20)
search_entry.grid(row=0, column=1, padx=5)

ttk.Label(filter_frame, text="Category:").grid(
    row=0, column=2, padx=5
)
filter_category = ttk.Combobox(
    filter_frame,
    values=["All"] + CATEGORIES,
    state="readonly",
    width=16
)
filter_category.grid(row=0, column=3, padx=5)
filter_category.set("All")

table_frame = ttk.Frame(expense_tab)
table_frame.pack(fill="both", expand=True, pady=8)

columns = ("title", "amount", "category", "date")

expense_tree = ttk.Treeview(
    table_frame, columns=columns, show="headings"
)

expense_tree.heading("title", text="Title")
expense_tree.heading("amount", text="Amount (₹)")
expense_tree.heading("category", text="Category")
expense_tree.heading("date", text="Date")

expense_tree.column("title", width=250)
expense_tree.column("amount", width=120, anchor="e")
expense_tree.column("category", width=160)
expense_tree.column("date", width=130)

scrollbar = ttk.Scrollbar(
    table_frame, orient="vertical",
    command=expense_tree.yview
)
expense_tree.configure(yscrollcommand=scrollbar.set)

expense_tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

total_label = ttk.Label(
    expense_tab,
    text="Total Expenses: ₹0.00",
    font=("Arial", 13, "bold")
)
total_label.pack(anchor="w", pady=5)


# -------------------- REPORT TAB --------------------

monthly_frame = ttk.LabelFrame(
    report_tab, text="Monthly Report", padding=10
)
monthly_frame.pack(fill="x", pady=5)

ttk.Label(
    monthly_frame, text="Month (YYYY-MM):"
).grid(row=0, column=0, padx=5, pady=5)

month_entry = ttk.Entry(monthly_frame, width=15)
month_entry.grid(row=0, column=1, padx=5, pady=5)
month_entry.insert(0, date.today().strftime("%Y-%m"))

monthly_result = ttk.Label(
    monthly_frame,
    text="Enter a month and generate a report."
)
monthly_result.grid(
    row=1, column=0, columnspan=3,
    sticky="w", padx=5, pady=5
)

range_frame = ttk.LabelFrame(
    report_tab, text="Date-Range Report", padding=10
)
range_frame.pack(fill="x", pady=5)

ttk.Label(
    range_frame, text="Start date (YYYY-MM-DD):"
).grid(row=0, column=0, padx=5, pady=5)

start_date_entry = ttk.Entry(range_frame, width=15)
start_date_entry.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(
    range_frame, text="End date (YYYY-MM-DD):"
).grid(row=0, column=2, padx=5, pady=5)

end_date_entry = ttk.Entry(range_frame, width=15)
end_date_entry.grid(row=0, column=3, padx=5, pady=5)

range_result = ttk.Label(
    range_frame, text="Choose a date range."
)
range_result.grid(
    row=1, column=0, columnspan=4,
    sticky="w", padx=5, pady=5
)

report_buttons = ttk.Frame(report_tab)
report_buttons.pack(fill="x", pady=5)

# Pie chart area inside the Reports tab
chart_frame = ttk.LabelFrame(
    report_tab,
    text="Category-wise Spending",
    padding=5
)
chart_frame.pack(fill="both", expand=True, pady=5)

chart_figure = Figure(figsize=(6, 3.5), dpi=100)
chart_ax = chart_figure.add_subplot(111)

chart_canvas = FigureCanvasTkAgg(
    chart_figure, master=chart_frame
)
chart_canvas.get_tk_widget().pack(
    fill="both", expand=True
)

# Monthly Spending Bar Chart
monthly_chart_frame = ttk.LabelFrame(
    report_tab,
    text="Monthly Spending Comparison",
    padding=5
)

monthly_chart_frame.pack(
    fill="both",
    expand=True,
    pady=5
)

monthly_figure = Figure(figsize=(6, 3), dpi=100)
monthly_ax = monthly_figure.add_subplot(111)

monthly_canvas = FigureCanvasTkAgg(
    monthly_figure,
    master=monthly_chart_frame
)

monthly_canvas.get_tk_widget().pack(
    fill="both",
    expand=True
)


# -------------------- BUDGET TAB --------------------

budget_frame = ttk.LabelFrame(
    budget_tab, text="Monthly Budget", padding=15
)
budget_frame.pack(fill="x", pady=10)

ttk.Label(
    budget_frame, text="Monthly budget (₹):"
).grid(row=0, column=0, padx=5, pady=8)

budget_entry = ttk.Entry(budget_frame, width=20)
budget_entry.grid(row=0, column=1, padx=5, pady=8)
budget_entry.insert(0, str(monthly_budget))

budget_status_label = ttk.Label(
    budget_tab, text="", font=("Arial", 12),
    justify="left"
)
budget_status_label.pack(anchor="w", pady=15)






# ---------------- CATEGORY BUDGET FUNCTIONS ----------------

def save_category_budget_settings():
    global category_budgets

    new_budgets = {}

    try:
        for category, entry in category_budget_entries.items():
            value = entry.get().strip()

            # Empty field means no budget for this category
            if not value:
                continue

            amount = float(value)

            if amount <= 0:
                messagebox.showerror(
                    "Invalid Budget",
                    f"{category} budget must be greater than zero."
                )
                return

            new_budgets[category] = amount

        # Save all category budgets
        save_category_budgets(new_budgets)
        category_budgets = new_budgets

        # Update displayed spending status
        refresh_category_budget_status()

        messagebox.showinfo(
            "Success",
            "Category budgets saved successfully!"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Budget",
            "Please enter valid positive numbers."
        )

    except OSError as error:
        messagebox.showerror(
            "Save Error",
            f"Could not save category budgets:\n{error}"
        )


def refresh_category_budget_status():
    current_month = date.today().strftime("%Y-%m")

    results = get_category_budget_status(
        expenses,
        category_budgets,
        current_month
    )

    for category, label in category_budget_status_labels.items():
        result = results.get(category)

        if result is None:
            label.config(text="No budget set")
            continue

        spent = result["spent"]
        remaining = result["remaining"]

        if result["exceeded"]:
            status = f"Budget exceeded by ₹{abs(remaining):.2f}!"
        else:
            status = f"₹{remaining:.2f} remaining"

        label.config(
            text=f"Spent ₹{spent:.2f} | {status}"
        )



# ---------------- CATEGORY BUDGETS ----------------

category_budget_frame = ttk.LabelFrame(
    budget_tab,
    text="Category-wise Monthly Budgets",
    padding=10
)
category_budget_frame.pack(fill="both", expand=True, pady=10)

category_budget_entries = {}
category_budget_status_labels = {}

for row, category in enumerate(CATEGORIES):
    ttk.Label(
        category_budget_frame,
        text=category
    ).grid(row=row, column=0, padx=5, pady=5, sticky="w")

    entry = ttk.Entry(category_budget_frame, width=15)
    entry.grid(row=row, column=1, padx=5, pady=5)

    entry.insert(0, str(category_budgets.get(category, "")))
    category_budget_entries[category] = entry

    status_label = ttk.Label(
        category_budget_frame,
        text="No budget set"
    )
    status_label.grid(row=row, column=2, padx=5, pady=5, sticky="w")

    category_budget_status_labels[category] = status_label

ttk.Button(
    category_budget_frame,
    text="Save Category Budgets",
    command=save_category_budget_settings
).grid(
    row=len(CATEGORIES),
    column=0,
    columnspan=3,
    pady=10
)



# -------------------- REFRESH FUNCTIONS --------------------

def refresh_expense_table():
    expense_tree.delete(*expense_tree.get_children())

    search_text = search_entry.get().strip().lower()
    chosen_category = filter_category.get()

    for index, item in enumerate(expenses):
        title = str(item.get("title", ""))
        category = str(item.get("category", "Other"))

        if search_text and search_text not in title.lower():
            continue

        if chosen_category != "All" and category != chosen_category:
            continue

        expense_tree.insert(
            "",
            "end",
            iid=str(index),
            values=(
                title,
                f'{float(item.get("amount", 0)):.2f}',
                category,
                item.get("date", "")
            )
        )

    total = sum(
        float(item.get("amount", 0)) for item in expenses
    )
    total_label.config(
        text=f"Total Expenses: ₹{total:.2f}"
    )


def refresh_monthly_report():
    month = month_entry.get().strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        monthly_result.config(
            text="Enter the month in YYYY-MM format."
        )
        return

    matching = [
        item for item in expenses
        if str(item.get("date", "")).startswith(month)
    ]

    total = sum(
        float(item.get("amount", 0)) for item in matching
    )

    category_totals = {}

    for item in matching:
        category = item.get("category", "Other")
        category_totals[category] = (
            category_totals.get(category, 0)
            + float(item.get("amount", 0))
        )

    details = ", ".join(
        f"{name}: ₹{amount:.2f}"
        for name, amount in category_totals.items()
    )

    if not details:
        details = "No expenses recorded."

    monthly_result.config(
        text=f"Month: {month} | Total: ₹{total:.2f}\n{details}"
    )


def refresh_date_range_report():
    start = start_date_entry.get().strip()
    end = end_date_entry.get().strip()

    if not valid_date(start) or not valid_date(end):
        range_result.config(
            text="Enter valid dates in YYYY-MM-DD format."
        )
        return

    if start > end:
        range_result.config(
            text="Start date must not be after end date."
        )
        return

    matching = [
        item for item in expenses
        if start <= str(item.get("date", "")) <= end
    ]

    total = sum(
        float(item.get("amount", 0)) for item in matching
    )

    range_result.config(
        text=(
            f"From {start} to {end}: "
            f"{len(matching)} expenses | Total: ₹{total:.2f}"
        )
    )


def update_category_chart():
    chart_ax.clear()

    category_totals = {}

    for item in expenses:
        category = item.get("category", "Other")
        amount = float(item.get("amount", 0))

        if amount > 0:
            category_totals[category] = (
                category_totals.get(category, 0) + amount
            )

    if category_totals:
        chart_ax.pie(
            list(category_totals.values()),
            labels=list(category_totals.keys()),
            autopct="%1.1f%%",
            startangle=90
        )
        chart_ax.set_title("Spending by Category")
        chart_ax.axis("equal")
    else:
        chart_ax.text(
            0.5, 0.5,
            "No expenses to display",
            ha="center", va="center"
        )
        chart_ax.set_title("Spending by Category")

    chart_figure.tight_layout()
    chart_canvas.draw_idle()


def update_monthly_chart():
    monthly_ax.clear()

    monthly_totals = {}

    for item in expenses:
        expense_date = str(item.get("date", ""))

        if len(expense_date) >= 7:
            month = expense_date[:7]
            amount = float(item.get("amount", 0))

            monthly_totals[month] = (
                monthly_totals.get(month, 0) + amount
            )

    if monthly_totals:
        months = sorted(monthly_totals.keys())

        amounts = [
            monthly_totals[month]
            for month in months
        ]

        monthly_ax.bar(months, amounts)

        monthly_ax.set_title("Monthly Spending")
        monthly_ax.set_xlabel("Month")
        monthly_ax.set_ylabel("Amount (₹)")

        monthly_ax.tick_params(
            axis="x",
            rotation=45
        )

    else:
        monthly_ax.text(
            0.5,
            0.5,
            "No expenses to display",
            ha="center",
            va="center"
        )

    monthly_figure.tight_layout()
    monthly_canvas.draw_idle()



def refresh_budget_status():
    current_month = date.today().strftime("%Y-%m")

    try:
        spent, remaining, percentage = calculate_budget_status(
            expenses, monthly_budget, current_month
        )
    except (ValueError, TypeError) as error:
        budget_status_label.config(
            text=f"Budget error: {error}"
        )
        return

    status = (
        "Warning: You have exceeded your budget!"
        if remaining < 0
        else "Good! You are within your budget."
    )

    budget_status_label.config(
        text=(
            f"Month: {current_month}\n"
            f"Monthly budget: ₹{monthly_budget:.2f}\n"
            f"Amount spent: ₹{spent:.2f}\n"
            f"Remaining: ₹{remaining:.2f}\n"
            f"Budget used: {percentage:.1f}%\n\n"
            f"{status}"
        )
    )


def refresh_all():
    refresh_expense_table()
    refresh_monthly_report()
    refresh_date_range_report()
    refresh_budget_status()
    update_category_chart()
    update_monthly_chart()


# -------------------- EXPENSE ACTIONS --------------------

def clear_form():
    global selected_index
    selected_index = None

    title_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    category_box.set("Food")

    date_entry.delete(0, tk.END)
    date_entry.insert(0, date.today().isoformat())

    for selected in expense_tree.selection():
        expense_tree.selection_remove(selected)


def add_expense():
    title = title_entry.get().strip()
    amount_text = amount_entry.get().strip()
    category = category_box.get()
    expense_date = date_entry.get().strip()

    if not title:
        messagebox.showerror(
            "Input Error", "Please enter an expense title."
        )
        return

    try:
        amount = float(amount_text)
        if amount <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror(
            "Input Error", "Enter an amount greater than zero."
        )
        return

    if not valid_date(expense_date):
        messagebox.showerror(
            "Input Error", "Use the date format YYYY-MM-DD."
        )
        return

    expenses.append({
        "title": title,
        "amount": amount,
        "category": category,
        "date": expense_date
    })

    try:
        save_expenses(expenses)
    except OSError as error:
        expenses.pop()
        messagebox.showerror(
            "Save Error", f"Could not save expense:\n{error}"
        )
        return

    clear_form()
    refresh_all()
    messagebox.showinfo("Success", "Expense added successfully.")


def select_expense(event=None):
    global selected_index

    selection = expense_tree.selection()
    if not selection:
        return

    selected_index = int(selection[0])
    item = expenses[selected_index]

    title_entry.delete(0, tk.END)
    title_entry.insert(0, item.get("title", ""))

    amount_entry.delete(0, tk.END)
    amount_entry.insert(0, str(item.get("amount", "")))

    category_box.set(item.get("category", "Other"))

    date_entry.delete(0, tk.END)
    date_entry.insert(
        0, item.get("date", date.today().isoformat())
    )


def update_expense():
    global selected_index

    if selected_index is None:
        messagebox.showwarning(
            "Select Expense", "Select an expense from the table first."
        )
        return

    title = title_entry.get().strip()
    amount_text = amount_entry.get().strip()
    category = category_box.get()
    expense_date = date_entry.get().strip()

    if not title:
        messagebox.showerror(
            "Input Error", "Please enter an expense title."
        )
        return

    try:
        amount = float(amount_text)
        if amount <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror(
            "Input Error", "Enter an amount greater than zero."
        )
        return

    if not valid_date(expense_date):
        messagebox.showerror(
            "Input Error", "Use the date format YYYY-MM-DD."
        )
        return

    old_item = expenses[selected_index]

    expenses[selected_index] = {
        "title": title,
        "amount": amount,
        "category": category,
        "date": expense_date
    }

    try:
        save_expenses(expenses)
    except OSError as error:
        expenses[selected_index] = old_item
        messagebox.showerror(
            "Save Error", f"Could not update expense:\n{error}"
        )
        return

    clear_form()
    refresh_all()
    messagebox.showinfo("Success", "Expense updated successfully.")


def delete_expense():
    selection = expense_tree.selection()

    if not selection:
        messagebox.showwarning(
            "Select Expense", "Select an expense from the table first."
        )
        return

    index = int(selection[0])

    if not messagebox.askyesno(
        "Confirm Delete", "Do you want to delete this expense?"
    ):
        return

    removed_item = expenses.pop(index)

    try:
        save_expenses(expenses)
    except OSError as error:
        expenses.insert(index, removed_item)
        messagebox.showerror(
            "Save Error", f"Could not delete expense:\n{error}"
        )
        return

    clear_form()
    refresh_all()
    messagebox.showinfo("Success", "Expense deleted successfully.")


# -------------------- FILTERS --------------------

def reset_filter():
    search_entry.delete(0, tk.END)
    filter_category.set("All")
    refresh_expense_table()


# -------------------- BUDGET ACTION --------------------

def set_monthly_budget():
    global monthly_budget

    try:
        amount = float(budget_entry.get().strip())
        if amount <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror(
            "Invalid Budget",
            "Enter a valid budget greater than zero."
        )
        return

    try:
        save_budget(amount)
    except (OSError, ValueError) as error:
        messagebox.showerror(
            "Save Error", f"Could not save budget:\n{error}"
        )
        return

    monthly_budget = amount
    refresh_budget_status()

    messagebox.showinfo(
        "Success", "Monthly budget saved successfully."
    )


# ---------------- CATEGORY BUDGET FUNCTIONS ----------------

def save_category_budget_settings():
    global category_budgets

    new_budgets = {}

    try:
        for category, entry in category_budget_entries.items():
            value = entry.get().strip()

            # Allow an empty field to mean no budget
            if not value:
                continue

            amount = float(value)

            if amount <= 0:
                messagebox.showerror(
                    "Invalid Budget",
                    f"{category} budget must be greater than zero."
                )
                return

            new_budgets[category] = amount

        # Save budgets to category_budgets.json
       
        messagebox.showinfo(
            "Success",
            "Category budgets saved successfully!"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Budget",
            "Please enter valid numbers in the budget fields."
        )

    except OSError as error:
        messagebox.showerror(
            "Save Error",
            f"Could not save category budgets:\n{error}"
        )


def refresh_category_budget_status():
    current_month = date.today().strftime("%Y-%m")

    results = get_category_budget_status(
        expenses,
        category_budgets,
        current_month
    )

    for category, label in category_budget_status_labels.items():
        result = results.get(category)

        if result is None:
            label.config(text="No budget set")
            continue

        spent = result["spent"]
        remaining = result["remaining"]

        if result["exceeded"]:
            status = f"Budget exceeded by ₹{abs(remaining):.2f}!"
        else:
            status = f"₹{remaining:.2f} remaining"

        label.config(
            text=f"Spent ₹{spent:.2f} | {status}"
        )



# -------------------- CSV EXPORT --------------------

def export_csv():
    if not expenses:
        messagebox.showinfo(
            "No Data", "There are no expenses to export."
        )
        return

    path = filedialog.asksaveasfilename(
        title="Export Expenses",
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv")],
        initialfile="expenses_export.csv"
    )

    if not path:
        return

    try:
        with open(
            path, "w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["title", "amount", "category", "date"]
            )
            writer.writeheader()

            for item in expenses:
                writer.writerow({
                    "title": item.get("title", ""),
                    "amount": item.get("amount", 0),
                    "category": item.get("category", "Other"),
                    "date": item.get("date", "")
                })

        messagebox.showinfo(
            "Export Complete", f"Expenses exported to:\n{path}"
        )

    except OSError as error:
        messagebox.showerror(
            "Export Error", f"Could not export CSV:\n{error}"
        )


# ---------------- FILTER EXPENSES BY AMOUNT ----------------

def filter_expenses_by_amount(expenses, minimum, maximum):
    matching_expenses = []

    for item in expenses:
        amount = float(item.get("amount", 0))

        if minimum <= amount <= maximum:
            matching_expenses.append(item)

    return matching_expenses


def show_expenses_by_amount():
    from tkinter import simpledialog

    minimum = simpledialog.askfloat(
        "Minimum Amount",
        "Enter minimum amount (₹):",
        minvalue=0
    )

    if minimum is None:
        return

    maximum = simpledialog.askfloat(
        "Maximum Amount",
        "Enter maximum amount (₹):",
        minvalue=minimum
    )

    if maximum is None:
        return

    results = filter_expenses_by_amount(
        expenses, minimum, maximum
    )

    if not results:
        messagebox.showinfo(
            "Search Results",
            "No expenses found in this amount range."
        )
        return

    report = (
        f"Expenses between ₹{minimum:.2f} "
        f"and ₹{maximum:.2f}\n\n"
    )

    for item in results:
        title = item.get("title", "Untitled")
        category = item.get("category", "Other")
        amount = float(item.get("amount", 0))
        expense_date = item.get("date", "Unknown date")

        report += (
            f"{title} | {category} | ₹{amount:.2f} "
            f"| {expense_date}\n"
        )

    messagebox.showinfo("Search Results", report)






# -------------------- BUTTONS --------------------

ttk.Button(
    button_frame, text="Add Expense", command=add_expense
).pack(side="left", padx=4)

ttk.Button(
    button_frame, text="Update Selected", command=update_expense
).pack(side="left", padx=4)

ttk.Button(
    button_frame, text="Delete Selected", command=delete_expense
).pack(side="left", padx=4)

ttk.Button(
    button_frame, text="Clear Form", command=clear_form
).pack(side="left", padx=4)

ttk.Button(
    filter_frame,
    text="Filter by Amount",
    command=show_expenses_by_amount
).grid(row=0, column=6, padx=5)

ttk.Button(
    filter_frame, text="Reset Filter",
    command=reset_filter
).grid(row=0, column=5, padx=5)

ttk.Button(
    report_buttons,
    text="Generate Monthly Report",
    command=refresh_monthly_report
).pack(side="left", padx=4)

ttk.Button(
    report_buttons,
    text="Generate Date-Range Report",
    command=refresh_date_range_report
).pack(side="left", padx=4)

ttk.Button(
    report_buttons,
    text="Export CSV",
    command=export_csv
).pack(side="left", padx=4)

ttk.Button(
    budget_frame,
    text="Save Monthly Budget",
    command=set_monthly_budget
).grid(row=0, column=2, padx=8, pady=8)

expense_tree.bind("<<TreeviewSelect>>", select_expense)

# Initial display
refresh_all()


# ---------------- CATEGORY SPENDING RANKING ----------------

# ---------------- FILTER EXPENSES BY AMOUNT ----------------

def filter_expenses_by_amount(expenses, minimum, maximum):
    matching_expenses = []

    for item in expenses:
        amount = float(item.get("amount", 0))

        if minimum <= amount <= maximum:
            matching_expenses.append(item)

    return matching_expenses


def show_expenses_by_amount():
    from tkinter import simpledialog

    minimum = simpledialog.askfloat(
        "Minimum Amount",
        "Enter minimum amount (₹):",
        minvalue=0
    )

    if minimum is None:
        return

    maximum = simpledialog.askfloat(
        "Maximum Amount",
        "Enter maximum amount (₹):",
        minvalue=minimum
    )

    if maximum is None:
        return

    results = filter_expenses_by_amount(
        expenses, minimum, maximum
    )

    if not results:
        messagebox.showinfo(
            "Search Results",
            "No expenses found in this amount range."
        )
        return

    report = f"Expenses between ₹{minimum:.2f} and ₹{maximum:.2f}\n\n"

    for item in results:
        title = item.get("title", "Untitled")
        category = item.get("category", "Other")
        amount = float(item.get("amount", 0))
        expense_date = item.get("date", "Unknown date")

        report += (
            f"{title} | {category} | ₹{amount:.2f} "
            f"| {expense_date}\n"
        )

    messagebox.showinfo("Search Results", report)






root.mainloop()
