import tkinter as tk

def show_title_screen():
    frame_selection.pack_forget()
    frame_title.pack()

def show_selection_screen():
    frame_title.pack_forget()
    frame_selection.pack()

root = tk.Tk()
root.title("Приложение")
root.configure(bg="#F5DEB3")
root.resizable(False, False)
root.minsize(500, 750)
root.maxsize(500, 750)

# Титульник
frame_title = tk.Frame(root, bg="#F5DEB3")
frame_title.pack()

title_label1 = tk.Label(frame_title, text="Приветствую вас", font=("Times New Roman", 18),
                        bg="#F5DEB3", fg="#006400", width=38, anchor="center")
title_label1.pack(pady=(220, 0))

title_label2 = tk.Label(frame_title, text="в нашем саду!", font=("Times New Roman", 18),
                        bg="#F5DEB3", fg="#006400", width=38, anchor="center")
title_label2.pack(pady=(5, 0))

title_label3 = tk.Label(frame_title, text="для выбора режима нажмите", font=("Times New Roman", 10),
                        bg="#F5DEB3", fg="#006400", width=38, anchor="center")
title_label3.pack(pady=(100, 0))

title_label4 = tk.Label(frame_title, text="на любую кнопку 'Далее'", font=("Times New Roman", 10),
                        bg="#F5DEB3", fg="#006400", width=38, anchor="center")
title_label4.pack(pady=(2, 0))

title_button = tk.Button(frame_title, text="Далее", font=("Times New Roman", 14),
                         bg="#76FF7B", fg="#006400", command=show_selection_screen)
title_button.pack(pady=(50, 0))

# Выбор кнопки
frame_selection = tk.Frame(root, bg="#F5DEB3")

header_label = tk.Label(frame_selection, text="Выберите режим", font=("Times New Roman", 18),
                         bg="#F5DEB3", fg="#006400")
header_label.pack(pady=(20, 20))

def create_button(parent, text):
    btn = tk.Button(parent, text=text, font=("Times New Roman", 16),
                    bg="#76FF7B", fg="#006400", width=20, height=2)
    btn.pack(pady=50)

create_button(frame_selection, "ЭКСКУРСИЯ")
create_button(frame_selection, "КВЕСТ")
create_button(frame_selection, "СВОБОДНЫЙ РЕЖИМ")

back_button = tk.Button(frame_selection, text="← Назад", font=("Times New Roman", 18),
                        bg="#F5DEB3", fg="#006400", borderwidth=0, command=show_title_screen)
back_button.pack(pady=(30, 0))

show_title_screen()
root.mainloop()