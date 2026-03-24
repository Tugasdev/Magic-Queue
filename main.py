import tkinter as tk
import threading
from auto import auto_pick

window = tk.Tk()
window.title("Magic Queue")
window.geometry("400x325")

tk.Label(window, text="Welcome to Magic Queue!", font=("Cascadia Code", 20), pady=20).pack()

tk.Label(window, text="Select your Champion.", font=("Cascadia Code", 15)).pack()
champion = tk.Entry(window, width=45)
champion.pack()

textCheck = tk.Label(window, text="")
textCheck.pack()

tk.Label(window, text="Now the ban.", font=("Cascadia Code", 15)).pack()
tk.Label(window, text="If you don't want to ban, leave it empty.", font=("Cascadia Code", 8)).pack()
ban = tk.Entry(window, width=45)
ban.pack()

def buttonResponse():
    selectedChamp = champion.get()
    selectedBan = ban.get()

    if (len(selectedBan)< 2):
        selectedBan = None

    if (len(selectedChamp) < 2):
        textCheck['text'] = "The champion name need to have more than 1 character."

    else:
        # executa em thread para não travar a interface do Tkinter
        threading.Thread(
            target=auto_pick,
            args=(textCheck, selectedChamp, selectedBan),
            daemon=True
        ).start()

tk.Button(window, text="Lets Game!!", command=buttonResponse, font=("", 20), border=5).pack(pady=15)


window.mainloop()