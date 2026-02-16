import json
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path

file_dir = Path.home() / "telegram-sender"
file_dir.mkdir(parents=True, exist_ok=True)
config_file = file_dir / "config.json"
credentials = {}

def get_credentials():
    global credentials
    if config_file.exists():
        with open(config_file, 'r') as file:
            credentials = json.load(file)
            print(credentials)
            if not credentials:
                print("The dict is empty")
            else:
                print('The dict is filled.')

    else:
            with open(config_file, 'w') as file:
                input_window()

def incorrect_credentials():
    messagebox.showerror("Error", "Credentials are not correct Please Update the Credentials.")


def input_window():

    root = tk.Tk()
    root.title("Set up the Credentials")

    root_width = 375
    root_height = 100

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    x_pos = (screen_width / 2) - (root_width / 2)
    y_pos = (screen_height / 2) - (root_height / 2)

    root.geometry(f"{root_width}x{root_height}+{int(x_pos)}+{int(y_pos)}")    
    root.attributes(topmost=True)

    token_var = tk.StringVar()
    chat_id_var = tk.StringVar()

    def save_and_close_settings():

        token = token_var.get().strip()
        chat_id = chat_id_var.get().strip()

        if token == "" or chat_id == "":
            messagebox.showerror("Error", "Values are missing.")
            return

        credentials['BOT_TOKEN'] = token
        credentials['CHAT_ID'] = chat_id

        with open(config_file, 'w') as file:
            json.dump(credentials, file, indent=4)
        
        messagebox.showinfo("Updated", "Crediantials have been updated")
        
        root.destroy()

        return token, chat_id

    
    token_label = tk.Label(root, text="Bot Token", font=("Helvetica", 12))
    token_entry = ttk.Entry(root, textvariable=token_var, show="*", font=("Helvetica", 12))

    chat_id_label = tk.Label(root, text="Chat ID", font=("Helvetica", 12))
    chat_id_entry = ttk.Entry(root, textvariable=chat_id_var , font=("Helvetica", 12))
    
    style = ttk.Style()
    style.configure("TButton", font=("Helvetica", 10))

    close_button = ttk.Button(root, text="Close", command=root.destroy)
    save_close_button = ttk.Button(root, text="Save & Close", command=save_and_close_settings)

    root.columnconfigure(1, weight=1)
    token_label.grid(row=0, column=0, padx=5, pady=5, sticky='w')
    token_entry.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
    chat_id_label.grid(row=1, column=0, padx=5, pady=5, sticky='w')
    chat_id_entry.grid(row=1, column=1, padx=5, pady=5, sticky="ew")
    close_button.grid(row=2, column=1, padx=(30, 5), pady=5, sticky='w')
    save_close_button.grid(row=2, column=1, padx=(5, 50), pady=5, sticky='e')

    root.mainloop()

