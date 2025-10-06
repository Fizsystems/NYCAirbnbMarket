import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_style("whitegrid")


class NYC_Airbnb_GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("NYC Airbnb Market GUI")
        self.root.geometry("500x350")

        self.listings_path = ""
        self.calendar_path = ""
        self.reviews_path = ""
        self.listings = None
        self.calendar = None
        self.reviews = None

        tk.Label(root, text="NYC Airbnb Market Analysis", font=("Arial", 16)).pack(
            pady=10
        )

        tk.Button(root, text="Load Listings CSV", command=self.load_listings).pack(
            pady=5
        )
        tk.Button(
            root, text="Load Calendar CSV/Excel", command=self.load_calendar
        ).pack(pady=5)
        tk.Button(root, text="Load Reviews CSV/JSON", command=self.load_reviews).pack(
            pady=5
        )
        tk.Button(root, text="Clean & Merge Data", command=self.clean_merge).pack(
            pady=10
        )
        tk.Button(root, text="Run Visualizations", command=self.visualize).pack(pady=5)
        tk.Button(root, text="Save Merged CSV", command=self.save_merged).pack(pady=5)

    def load_listings(self):
        path = filedialog.askopenfilename(
            title="Select Listings CSV", filetypes=[("CSV Files", "*.csv")]
        )
        if path:
            self.listings_path = path
            self.listings = pd.read_csv(path)
            messagebox.showinfo("Loaded", f"Listings loaded: {os.path.basename(path)}")

    def load_calendar(self):
        path = filedialog.askopenfilename(
            title="Select Calendar Excel/CSV",
            filetypes=[("Excel/CSV Files", "*.xlsx;*.csv")],
        )
        if path:
            self.calendar_path = path
            if path.endswith(".csv"):
                self.calendar = pd.read_csv(path)
            else:
                self.calendar = pd.read_excel(path)
            messagebox.showinfo("Loaded", f"Calendar loaded: {os.path.basename(path)}")

    def load_reviews(self):
        path = filedialog.askopenfilename(
            title="Select Reviews CSV/JSON",
            filetypes=[("CSV/JSON Files", "*.csv;*.json")],
        )
        if path:
            self.reviews_path = path
            if path.endswith(".csv"):
                self.reviews = pd.read_csv(path)
            else:
                self.reviews = pd.read_json(path)
            messagebox.showinfo("Loaded", f"Reviews loaded: {os.path.basename(path)}")

    def clean_merge(self):
        if self.listings is None or self.calendar is None:
            messagebox.showwarning(
                "Error", "Please load Listings and Calendar data first"
            )
            return

        try:
            # Clean listings
            self.listings["price"] = (
                self.listings["price"].replace(r"[\$,]", "", regex=True).astype(float)
            )
            self.listings["price"].fillna(self.listings["price"].median(), inplace=True)
            self.listings["room_type"] = self.listings["room_type"].str.lower()

            if "date" in self.calendar.columns:
                self.calendar["date"] = pd.to_datetime(
                    self.calendar["date"], errors="coerce"
                )

            # Merge on 'id' and 'listing_id' if present
            if "id" in self.listings.columns and "listing_id" in self.calendar.columns:
                self.full_data = self.listings.merge(
                    self.calendar, left_on="id", right_on="listing_id", how="left"
                )
            else:
                self.full_data = self.listings.copy()

            messagebox.showinfo("Success", "Data cleaned and merged successfully!")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to clean/merge data:\n{e}")

    def visualize(self):
        if not hasattr(self, "full_data"):
            messagebox.showwarning("Error", "Please clean and merge data first")
            return

        try:
            # Average price by neighborhood
            if "neighborhood" in self.listings.columns:
                avg_price = (
                    self.listings.groupby("neighborhood")["price"]
                    .mean()
                    .sort_values(ascending=False)
                )
                plt.figure(figsize=(8, 5))
                sns.barplot(x=avg_price.head(10).index, y=avg_price.head(10).values)
                plt.xticks(rotation=45)
                plt.ylabel("Average Price")
                plt.title("Top 10 Most Expensive Neighborhoods")
                plt.show()

            # Room type distribution
            if "room_type" in self.listings.columns:
                room_counts = self.listings["room_type"].value_counts()
                plt.figure(figsize=(6, 4))
                sns.barplot(x=room_counts.index, y=room_counts.values)
                plt.title("Room Type Distribution")
                plt.show()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to visualize data:\n{e}")

    def save_merged(self):
        if not hasattr(self, "full_data"):
            messagebox.showwarning("Error", "No merged data to save")
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            title="Save Merged CSV",
        )
        if path:
            self.full_data.to_csv(path, index=False)
            messagebox.showinfo(
                "Saved", f"Merged data saved to: {os.path.basename(path)}"
            )


# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = NYC_Airbnb_GUI(root)
    root.mainloop()
