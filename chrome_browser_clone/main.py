import tkinter as tk
from tkinter import ttk

class ChromeClone(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Chrome Clone")
        self.geometry("800x600")
        self.url = tk.StringVar()

        self.url_entry = tk.Entry(self, textvariable=self.url, width=50)
        self.url_entry.pack(padx=10, pady=10)

        self.navbar = tk.Frame(self)
        self.navbar.pack(padx=10, pady=10)

        self.back_button = tk.Button(self.navbar, text="Back", command=self.back)
        self.back_button.pack(side=tk.LEFT)

        self.forward_button = tk.Button(self.navbar, text="Forward", command=self.forward)
        self.forward_button.pack(side=tk.LEFT)

        self.refresh_button = tk.Button(self.navbar, text="Refresh", command=self.refresh)
        self.refresh_button.pack(side=tk.LEFT)

        self.browser_frame = tk.Frame(self)
        self.browser_frame.pack(fill=tk.BOTH, expand=True)

        self.browser = tk.Text(self.browser_frame)
        self.browser.pack(fill=tk.BOTH, expand=True)

    def back(self):
        pass

    def forward(self):
        pass

    def refresh(self):
        self.browser.delete(1.0, tk.END)
        self.browser.insert(tk.END, "Refreshing...")

if __name__ == "__main__":
    chrome_clone = ChromeClone()
    chrome_clone.mainloop()