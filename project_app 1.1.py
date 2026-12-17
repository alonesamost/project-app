import tkinter as tk

def show_title_screen():
    frame_selection.pack_forget()
    frame_quest.pack_forget()
    frame_title.pack()

def show_selection_screen():
    frame_title.pack_forget()
    frame_quest.pack_forget()
    frame_selection.pack()

def show_quest_screen():
    frame_selection.pack_forget()
    frame_quest.pack()

root = tk.Tk()
root.title("Приложение")
root.configure(bg="#F5DEB3")
root.resizable(False, False)
root.minsize(500, 750)
root.maxsize(500, 750)

# Титульный экран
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

# Экран выбора режима
frame_selection = tk.Frame(root, bg="#F5DEB3")

header_label = tk.Label(frame_selection, text="Выберите режим", font=("Times New Roman", 18),
                         bg="#F5DEB3", fg="#006400")
header_label.pack(pady=(20, 20))

def create_button(parent, text, command):
    btn = tk.Button(parent, text=text, font=("Times New Roman", 16),
                    bg="#76FF7B", fg="#006400", width=20, height=2, command=command)
    btn.pack(pady=50)

create_button(frame_selection, "ЭКСКУРСИЯ", lambda: None)
create_button(frame_selection, "КВЕСТ", show_quest_screen)
create_button(frame_selection, "СВОБОДНЫЙ РЕЖИМ", lambda: None)

back_button = tk.Button(frame_selection, text="← Назад", font=("Times New Roman", 18),
                        bg="#F5DEB3", fg="#006400", borderwidth=0, command=show_title_screen)
back_button.pack(pady=(30, 0))

# Экран квеста
frame_quest = tk.Frame(root, bg="#F5DEB3")

title_label = tk.Label(frame_quest, text="Найди их все!", font=("Times New Roman", 24), bg="#F5DEB3", fg="#006400")
title_label.pack(pady=(20, 0))

info_label = tk.Label(frame_quest, text="Активирован режим квеста, Ваша задача найти все растения, указанные снизу. Все кнопки пока серые, но при каждой активации нужного растения, которое указано на кнопке, "
                                 "она будет становиться зеленой. Чтобы кнопка загорелась нужным цветом, Вам необходимо нажать на нее и отсканировать QR-код, который будет находиться около растения. "
                                 "В случае сканирования QR-кода несоответствующего названию растения, кнопка не засчитается. "
                                 "Удачи!",
                      font=("Times New Roman", 12), bg="#F5DEB3", fg="#006400", wraplength=470, justify="left")
info_label.pack(pady=(30, 0))

# Кнопки растений
for plant in ["Пальма", "Ель", "Бамбук"]:
    btn = tk.Button(frame_quest, text=plant, font=("Times New Roman", 16),
                    bg="#C0C0C0", fg="#000000", width=20, height=2)
    btn.pack(pady=30)

back_button_quest = tk.Button(frame_quest, text="← Назад", font=("Times New Roman", 18),
                              bg="#F5DEB3", fg="#006400", borderwidth=0, command=show_selection_screen)
back_button_quest.pack(pady=(30, 0))

show_title_screen()
root.mainloop()