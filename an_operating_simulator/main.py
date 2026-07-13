import tkinter as tk
from tkinter import ttk

class OperatingSystemSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Operating System Simulator")
        self.processes = {}

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(pady=10, expand=True)

        self.process_frame = tk.Frame(self.notebook)
        self.notebook.add(self.process_frame, text="Processes")

        self.file_system_frame = tk.Frame(self.notebook)
        self.notebook.add(self.file_system_frame, text="File System")

        self.process_listbox = tk.Listbox(self.process_frame)
        self.process_listbox.pack(pady=10)

        self.process_entry = tk.Entry(self.process_frame)
        self.process_entry.pack()

        self.add_process_button = tk.Button(self.process_frame, text="Add Process", command=self.add_process)
        self.add_process_button.pack()

        self.remove_process_button = tk.Button(self.process_frame, text="Remove Process", command=self.remove_process)
        self.remove_process_button.pack()

        self.file_system_listbox = tk.Listbox(self.file_system_frame)
        self.file_system_listbox.pack(pady=10)

        self.file_system_entry = tk.Entry(self.file_system_frame)
        self.file_system_entry.pack()

        self.add_file_button = tk.Button(self.file_system_frame, text="Add File", command=self.add_file)
        self.add_file_button.pack()

        self.remove_file_button = tk.Button(self.file_system_frame, text="Remove File", command=self.remove_file)
        self.remove_file_button.pack()

    def add_process(self):
        process_name = self.process_entry.get()
        if process_name:
            self.processes[process_name] = []
            self.process_listbox.insert(tk.END, process_name)
            self.process_entry.delete(0, tk.END)

    def remove_process(self):
        try:
            process_index = self.process_listbox.curselection()[0]
            process_name = self.process_listbox.get(process_index)
            self.process_listbox.delete(process_index)
            del self.processes[process_name]
        except:
            pass

    def add_file(self):
        file_name = self.file_system_entry.get()
        if file_name:
            self.file_system_listbox.insert(tk.END, file_name)
            self.file_system_entry.delete(0, tk.END)

    def remove_file(self):
        try:
            file_index = self.file_system_listbox.curselection()[0]
            self.file_system_listbox.delete(file_index)
        except:
            pass

if __name__ == "__main__":
    root = tk.Tk()
    app = OperatingSystemSimulator(root)
    root.mainloop()