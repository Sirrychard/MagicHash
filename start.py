from customtkinter import *
from AngelHashes.Zodon import Zodon_Hash
from AngelHashes.Thophia import Thophia_Hash
from AngelHashes.Stanef import Stanef_Hash
from AngelHashes.Nousynsis import Nousynsis_Hash
from AngelHashes.Madjehuti import Madjehuti_Hash
from AngelHashes.Elvir import Elvir_Hash
from AngelHashes.Elagape import Elagape_Hash
from AngelHashes.Algnosis import Algnosis_Hash
from AngelHashes.Agnoya import Agnoya_Hash
from tkinter import messagebox
import customtkinter as ctk



app = CTk() # define the app
app.geometry("500x400")

set_appearance_mode("dark")
set_default_color_theme("dark-blue")

# Custom font for angelic language
custom_font = ctk.CTkFont(family="Myfont", size=30)

# output set up
output = CTkTextbox(
    master=app,
    width=400,
    height=200,
    text_color="#32CD32",
    fg_color="#222222",
    font = custom_font
)

output_key = CTkTextbox(
    master=app,
    width=140,
    height=50,
    text_color="#c8f500",
    fg_color= "#222222"
)

# Frames for style
frame = CTkFrame(master=app, fg_color="#FCD499")
frame.pack(expand=True)

def submit_handler():
    print(f"User presents: {entry.get()} to the angel: {combobox.get()}")
    
    angel = combobox.get()
    message = entry.get()
    cipher = Acipher.get()

    if not cipher:
        messagebox.showerror("Please enter a cipher number")
        return

    try:
        cipher = int(cipher)
    except ValueError:
        messagebox.showerror("Cipher must be an integer!")
        return
    

    result = recieve_answer(message, cipher, angel)

    key =  result.pop(-1)

    format_result = " ".join(result)

    output.delete("1.0", "end") # Clear
    output.insert("1.0", format_result)

    output_key.delete("1.0", "end")
    output_key.insert("1.0", key)

# Receive answer method helper
def recieve_answer(message, cipher, angel):
    if angel.lower() == "thophia":
        answer = Thophia_Hash(message, cipher)
    elif angel.lower() == "zodon":
        answer = Zodon_Hash(message, cipher)
    elif angel.lower() == "stanef":
        answer = Stanef_Hash(message, cipher)
    elif angel.lower() == "nousynsis":
        answer = Nousynsis_Hash(message, cipher)
    elif angel.lower() == "madjehuti":
        answer = Madjehuti_Hash(message, cipher)
    elif angel.lower() == "elvir":
        answer = Elvir_Hash(message, cipher)
    elif angel.lower() == "elagape":
        answer = Elagape_Hash(message, cipher)
    elif angel.lower() == "algnosis":
        answer = Algnosis_Hash(message, cipher)
    elif angel.lower() == "agnoya":
        answer = Agnoya_Hash(message, cipher)
    else:
        print("No Angel Provided")
        answer = "No Angel Provided"
    return answer

label = CTkLabel(master=frame, text="Enter and Select Your Angel", text_color="black")
entry = CTkEntry(master=frame, placeholder_text="Send Your Message to the Angels", width=300)
Acipher = CTkEntry(master=frame, placeholder_text="Enter your Cipher: Must be Numbers", width=300)
btn = CTkButton(master=frame, text="Beseech Them", command=submit_handler, corner_radius=30, hover_color="#E22525")

# Angel Selection. Selects the specific Method of Hashing
combobox = CTkComboBox(master=frame, values=["Nousynsis", "Elagape", "Algnosis", "Thophia", "Stanef", "Agnoya", "Zodon", "Elvir", "Djehuti"])



label.pack(anchor="s", expand=True, pady=10, padx=30)
entry.pack(anchor="s", expand=True, pady=10, padx=30)
Acipher.pack(anchor="s", expand=True, pady=10, padx=30)
combobox.pack(anchor="s", expand=True, pady=10, padx=30)
btn.pack(anchor="n", expand=True, pady=10, padx=30)

output.pack(pady=15, padx=20)
output_key.pack(pady=15, padx=20)

app.mainloop()