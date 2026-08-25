import tkinter as tk

def gorev_ekle():
    gorev = entry_gorev.get()
    if gorev != "":
        listbox_gorevler.insert(tk.END, gorev)
        entry_gorev.delete(0, tk.END)

def gorev_sil():
    try:
        secili_index = listbox_gorevler.curselection()[0]
        listbox_gorevler.delete(secili_index)
    except IndexError:
        pass 

pencere = tk.Tk()
pencere.title("TO-DO-LİST")
pencere.geometry("400x450")
pencere.config(bg="#f0f0f0")

baslik = tk.Label(pencere, text="To Do List", font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#333")
baslik.pack(pady=10)

frame_giris = tk.Frame(pencere, bg="#f0f0f0")
frame_giris.pack(pady=10)

entry_gorev = tk.Entry(frame_giris, font=("Arial", 14), width=18)
entry_gorev.pack(side=tk.LEFT, padx=5)

btn_ekle = tk.Button(frame_giris, text="Görev Ekle", font=("Arial", 10, "bold"), bg="#4CAF50", fg="white", width=10, command=gorev_ekle)
btn_ekle.pack(side=tk.LEFT)

frame_liste = tk.Frame(pencere)
frame_liste.pack(pady=10)

listbox_gorevler = tk.Listbox(frame_liste, font=("Arial", 12), width=30, height=12, selectbackground="#a6a6a6")
listbox_gorevler.pack(side=tk.LEFT, fill=tk.BOTH)

frame_butonlar = tk.Frame(pencere, bg="#f0f0f0")
frame_butonlar.pack(pady=10)

btn_sil = tk.Button(frame_butonlar, text="Görev Sil", font=("Arial", 11), bg="#f44336", fg="white", width=12, command=gorev_sil)
btn_sil.pack(side=tk.LEFT, padx=10)

btn_temizle = tk.Button(frame_butonlar, text="Tümünü Sil", font=("Arial", 11), bg="#ff9800", fg="white", width=12, command=lambda: listbox_gorevler.delete(0, tk.END))
btn_temizle.pack(side=tk.LEFT, padx=10)

pencere.mainloop()