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
        self.root.geometry("500x300")

        self.listings_path = ""
        self.calendar_path = ""
        self.reviews_path = ""
        self.listings = None
        self.calendar = None
        self.reviews = None

        # Buttons
        tk.Label(root, text="NYC Airbnb Market Analysis", font=("Arial", 16)).pack(pady=10)
        
        tk.Button(root, text="Load Listings CSV", command=self.load_listings).pack(pady=5)
        tk.Button(root, text="Load Calendar Excel", command=self.load_calendar).pack(pady=5)
        tk.Button(root, text="Load Reviews JSON", command=self.load_reviews).pack(pady=5)
        tk.Button(root, text="Clean & Merge Data", command=self.clean_merge).pack(pady=10)
        tk.Button(root, text="Run Visualizations", command=self.visualize).pack(pady=10)

    def load_listings(self):
        path = filedialog.askopenfilename(title="Select Listings CSV", filetypes=[("CSV Files","*.csv")])
        if path:
            self.listings_path = path
            self.listings = pd.read_csv(path)
            messagebox.showinfo("Loaded", f"Listings loaded: {os.path.basename(path)}")

    def load_calendar(self):
        path = filedialog.askopenfilename(title="Select Calendar Excel", filetypes=[("Excel Files","*.xlsx")])
        if path:
            self.calendar_path = path
            self.calendar = pd.read_excel(path)
            messagebox.showinfo("Loaded", f"Calendar loaded: {os.path.basename(path)}")

    def load_reviews(self):
        path = filedialog.askopenfilename(title="Select Reviews JSON", filetypes=[("JSON Files","*.json")])
        if path:
            self.reviews_path = path
            self.reviews = pd.read_json(path)
            messagebox.showinfo("Loaded", f"Reviews loaded: {os.path.basename(path)}")

    def clean_merge(self):
        if self.listings is None or self.calendar is None:
            messagebox.showwarning("Error", "Please load Listings and Calendar data first")
            return
        
        # Clean listings
        self.listings['price'] = self.listings['price'].replace('[\$,]', '', regex=True).astype(float)
        self.listings['price'].fillna(self.listings['price'].median(), inplace=True)
        self.listings['room_type'] = self.listings['room_type'].str.lower()
        self.calendar['date'] = pd.to_datetime(self.calendar['date'])

        # Merge
        self.full_data = self.listings.merge(self.calendar, left_on='id', right_on='listing_id', how='left')
        messagebox.showinfo("Success", "Data cleaned and merged successfully!")

    def visualize(self):
        if
