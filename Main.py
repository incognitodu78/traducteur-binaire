from tkinter import *
import threading

reverse_mode = False
mode_label = None

def traduire(texte):
    global reverse_mode
    if reverse_mode:
        return binary_to_text(texte)
    else:
        return text_to_binary(texte)

def text_to_binary(texte):
    return ' '.join(format(ord(char), '08b') for char in texte)


def binary_to_text(binary_text):
    binary_list = binary_text.split()

    for bin_char in binary_list:
        if not all(c in "01" for c in bin_char):
            return "⚠️ Une erreur c'est produite ! ⚠️"

    return ''.join(chr(int(bin_char, 2)) for bin_char in binary_list)

def toggle_translation():
    global reverse_mode, mode_label
    reverse_mode = not reverse_mode
    print("Mode inversé :", "Binaire -> Texte" if reverse_mode else "Texte -> Binaire")

    if mode_label:
        mode_label.after(0, lambda: mode_label.config(text="Mode : Binaire -> Texte" if reverse_mode else "Mode : Texte -> Binaire"))


def start_tk():
    global mode_label
    tk = Tk()
    tk.title("Traducteur Binaire")

    btn = Button(tk, text="Appuyez ici pour inverser le sens de traduction.", command=toggle_translation)
    btn.pack()

    mode_label = Label(tk, text="Mode : Texte -> Binaire")
    mode_label.pack()

    tk.mainloop()

tk_thread = threading.Thread(target=start_tk)
tk_thread.daemon = True
tk_thread.start()

while True:
    user_input = input("Entrez du texte ou du binaire : ")
    resultat = traduire(user_input)
    print(f"Résultat : {resultat}\n")