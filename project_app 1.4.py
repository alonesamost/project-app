import tkinter as tk
from PIL import Image, ImageTk
import requests
from io import BytesIO

root = tk.Tk()
root.title("Приложение")
root.configure(bg="#F5DEB3")
root.resizable(False, False)
root.minsize(500, 750)
root.maxsize(500, 750)

# Функция для создания кнопок
def create_button(parent, text, command):
    btn = tk.Button(parent, text=text, font=("Times New Roman", 16),
                    bg="#76FF7B", fg="#006400", width=20, height=2, command=command)
    btn.pack(pady=50)

# Главный экран
def show_title_screen():
    for widget in root.winfo_children():
        widget.destroy()

    frame_title = tk.Frame(root, bg="#F5DEB3")
    frame_title.pack()

    title_label1 = tk.Label(frame_title, text="Приветствую Вас", font=("Times New Roman", 18),
                            bg="#F5DEB3", fg="#006400", width=38, anchor="center")
    title_label1.pack(pady=(220, 0))

    title_label2 = tk.Label(frame_title, text="в нашем саду!", font=("Times New Roman", 18),
                            bg="#F5DEB3", fg="#006400", width=38, anchor="center")
    title_label2.pack(pady=(5, 0))

    title_label3 = tk.Label(frame_title, text="Для выбора режима нажмите", font=("Times New Roman", 10),
                            bg="#F5DEB3", fg="#006400", width=38, anchor="center")
    title_label3.pack(pady=(100, 0))

    title_label4 = tk.Label(frame_title, text="на кнопку Далее", font=("Times New Roman", 10),
                            bg="#F5DEB3", fg="#006400", width=38, anchor="center")
    title_label4.pack(pady=(2, 0))

    title_button = tk.Button(frame_title, text="Далее", font=("Times New Roman", 14),
                             bg="#76FF7B", fg="#006400", command=show_selection_screen)
    title_button.pack(pady=(50, 0))

# Экран выбора режима
def show_selection_screen():
    for widget in root.winfo_children():
        widget.destroy()

    frame_selection = tk.Frame(root, bg="#F5DEB3")
    frame_selection.pack()

    header_label = tk.Label(frame_selection, text="Выберите режим", font=("Times New Roman", 18),
                            bg="#F5DEB3", fg="#006400")
    header_label.pack(pady=(20, 20))

    create_button(frame_selection, "ЭКСКУРСИЯ", main_screen)
    create_button(frame_selection, "КВЕСТ", show_quest_screen)
    create_button(frame_selection, "СВОБОДНЫЙ РЕЖИМ", show_free_mode_screen)  # Теперь ведет к свободному режиму

    back_button = tk.Button(frame_selection, text="← Назад", font=("Times New Roman", 18),
                            bg="#F5DEB3", fg="#006400", borderwidth=0, command=show_title_screen)
    back_button.pack(pady=(30, 0))

# Экран квеста
def show_quest_screen():
    for widget in root.winfo_children():
        widget.destroy()

    frame_quest = tk.Frame(root, bg="#F5DEB3")
    frame_quest.pack()

    title_label = tk.Label(frame_quest, text="Найди их все!", font=("Times New Roman", 24), bg="#F5DEB3",
                           fg="#006400")
    title_label.pack(pady=(20, 0))

    info_label = tk.Label(frame_quest,
                          text="Активирован режим квеста, Ваша задача найти все растения, указанные снизу. "
                               "Все кнопки пока серые, но при каждой активации нужного растения, которое указано на кнопке, "
                               "она будет становиться зеленой. Чтобы кнопка загорелась нужным цветом, Вам необходимо нажать на нее и отсканировать QR-код, который будет находиться около растения. "
                               "В случае сканирования QR-кода несоответствующего названию растения, кнопка не засчитается. "
                               "Удачи!", font=("Times New Roman", 12), bg="#F5DEB3", fg="#006400", wraplength=470,
                          justify="left")
    info_label.pack(pady=(30, 0))

    for plant in ["Пальма", "Ель", "Бамбук"]:
        btn = tk.Button(frame_quest, text=plant, font=("Times New Roman", 16),
                        bg="#C0C0C0", fg="#000000", width=20, height=2, command=show_camera_screen)
        btn.pack(pady=30)

    back_button_quest = tk.Button(frame_quest, text="← Назад", font=("Times New Roman", 18),
                                  bg="#F5DEB3", fg="#006400", borderwidth=0, command=show_selection_screen)
    back_button_quest.pack(pady=(30, 0))

# Экран камеры
def show_camera_screen():
    camera_window = tk.Toplevel(root)
    camera_window.title("Сканер QR-кодов")
    camera_window.configure(bg="#F5DEB3")
    camera_window.minsize(500, 750)
    camera_window.maxsize(500, 750)

    info_label = tk.Label(camera_window,
                          text="Нажмите на иконку ниже для сканирования QR-кода, и узнавайте про растения чуть больше!",
                          font=("Times New Roman", 18), bg="#F5DEB3", fg="#006400", width=38, wraplength=470,
                          justify="center")
    info_label.pack(pady=(40, 0))

    url = "https://cdn-icons-png.flaticon.com/128/1260/1260053.png"
    response = requests.get(url)
    img_data = response.content
    img = Image.open(BytesIO(img_data))
    img = img.resize((240, 240), Image.LANCZOS)
    photo = ImageTk.PhotoImage(img)

    image_button = tk.Button(camera_window, image=photo, bg="#F5DEB3", borderwidth=0,
                             command=lambda: print("Изображение нажато!"))
    image_button.image = photo
    image_button.pack(pady=(150, 0))

    back_button = tk.Button(camera_window, text="← Назад", font=("Times New Roman", 18),
                            bg="#F5DEB3", fg="#006400", borderwidth=0, command=camera_window.destroy)
    back_button.pack(pady=(50, 0))

# Экран экскурсии
def main_screen():
    for widget in root.winfo_children():
        widget.destroy()

    frame_main = tk.Frame(root, bg="#F5DEB3")
    frame_main.pack()

    title_label = tk.Label(frame_main, text="Добро пожаловать на экскурсию", font=("Times New Roman", 24), bg="#F5DEB3", fg="#006400")
    title_label.pack(pady=(20, 0))

    title_label = tk.Label(frame_main, text="по нашему саду!", font=("Times New Roman", 24), bg="#F5DEB3", fg="#006400")
    title_label.pack(pady=(1, 0))

    title_label = tk.Label(frame_main, text="Здесь и сейчас, Вы сможете получить новые знания и узнать "
                                            "интересные факты о растениях нашего сада.",
                           font=("Times New Roman", 12), bg="#F5DEB3", fg="#006400", wraplength=470, justify="left")
    title_label.pack(pady=(20, 0))

    title_label = tk.Label(frame_main, text="Для того, чтобы начать экскурсию", font=("Times New Roman", 10),
                           bg="#F5DEB3", fg="#006400", width=38, anchor="center")
    title_label.pack(pady=(100, 0))

    title_label = tk.Label(frame_main, text="нажмите на кнопку Начать", font=("Times New Roman", 10),
                           bg="#F5DEB3", fg="#006400", width=38, anchor="center")
    title_label.pack(pady=(2, 0))

    button_1 = tk.Button(root, text="Начать", font=("Times New Roman", 18), bg="#76FF7B", fg="#006400", command=oleander_info, width=24, height=2)
    button_1.pack(pady=(70, 0))

# Экран "Олеандр информация"
def oleander_info():
    for widget in root.winfo_children():
        widget.destroy()

    frame_title = tk.Frame(root, bg="#F5DEB3")
    frame_title.pack()

    title_label = tk.Label(frame_title, text="Олеандр", font=("Times New Roman", 26), bg="#F5DEB3", fg="#006400", width=38, anchor="center")
    title_label.pack(pady=(40, 0))

    info_label = tk.Label(frame_title, text="Олеандр обыкновенный — красивоцветущий вечнозелёный кустарник, "
                           "популярное комнатное растение. В субтропических регионах его широко используют в ландшафтном "
                           "дизайне для создания бордюров и живых изгородей. Селекционерами выведено множество сортов "
                           "растения, отличающихся размером, формой и окрасом цветов и листьев. Олеандр обыкновенный "
                           "ядовит, поэтому при его выращивании следует соблюдать осторожность.", font=("Times New Roman", 16), bg="#F5DEB3", fg="#006400", wraplength=470, justify="left")
    info_label.pack(pady=(30, 0))

    button_1 = tk.Button(root, text="Далее", font=("Times New Roman", 18), bg="#76FF7B", fg="#006400", command=hydrangea_info, width=24, height=2)
    button_1.pack(pady=(70, 0))

# Экран "Гортензия крупнолистная информация"
def hydrangea_info():
    for widget in root.winfo_children():
        widget.destroy()

    frame_title = tk.Frame(root, bg="#F5DEB3")
    frame_title.pack()

    title_label = tk.Label(frame_title, text="Гортензия крупнолистная", font=("Times New Roman", 26), bg="#F5DEB3", fg="#006400", width=38, anchor="center")
    title_label.pack(pady=(40, 0))

    info_label = tk.Label(frame_title, text="Гортензия крупнолистная — декоративный листопадный кустарник, "
                           "первоначально выведенный в Японии. Особую популярность гортензия крупнолистная приобрела "
                           "в XX веке, когда её стали повсеместно скрещивать с прочими видами, получая новые сорта и "
                           "гибриды. Сначала растение выращивали исключительно как оранжерейную культуру, но спустя "
                           "некоторое время появились сорта для открытого грунта. Растёт быстро, однако крайне "
                           "требовательна к почве и очень чувствительна к холодам.", font=("Times New Roman", 16), bg="#F5DEB3", fg="#006400", wraplength=470, justify="left")
    info_label.pack(pady=(30, 0))

    button_1 = tk.Button(root, text="Далее", font=("Times New Roman", 18), bg="#76FF7B", fg="#006400", command=magnolia_info, width=24, height=2)
    button_1.pack(pady=(70, 0))

# Экран "Магнолия крупноцветковая информация"
def magnolia_info():
    for widget in root.winfo_children():
        widget.destroy()

    frame_title = tk.Frame(root, bg="#F5DEB3")
    frame_title.pack()

    title_label = tk.Label(frame_title, text="Магнолия крупноцветковая", font=("Times New Roman", 26), bg="#F5DEB3", fg="#006400", width=38, anchor="center")
    title_label.pack(pady=(40, 0))

    info_label = tk.Label(frame_title, text="Магнолия крупноцветковая — вечнозелёное дерево, которое в Великобританию было впервые "
                           "завезено для культивации в 1726 году. Является одним из многих видов, впервые описанных "
                           "Линнеем в его работе «Система природы» в 1759 году. Листья, цветки и молодые ветки можно "
                           "использовать для получения эфирного масла. Из древесины изготавливали мебель, поддоны и шпон.", font=("Times New Roman", 16), bg="#F5DEB3", fg="#006400", wraplength=470, justify="left")
    info_label.pack(pady=(30, 0))

    button_1 = tk.Button(root, text="Вернуться", font=("Times New Roman", 18), bg="#76FF7B", fg="#006400", command=show_selection_screen, width=24, height=2)
    button_1.pack(pady=(70, 0))

# Экран свободного режима
def show_free_mode_screen():
    for widget in root.winfo_children():
        widget.destroy()

    frame_quest = tk.Frame(root, bg="#F5DEB3")
    frame_quest.pack()

    frame_main = tk.Frame(root, bg="#F5DEB3")
    frame_main.pack()

    title_label = tk.Label(frame_quest, text="Добро пожаловать в", font=("Times New Roman", 24), bg="#F5DEB3", fg="#006400")
    title_label.pack(pady=(20, 0))

    title_label = tk.Label(frame_quest, text="свободный режим!", font=("Times New Roman", 24), bg="#F5DEB3", fg="#006400")
    title_label.pack(pady=(1, 0))

    title_label = tk.Label(frame_main, text="Сейчас все в Ваших руках! Ходите и изучайте то, что нужно Вам.",
                           font=("Times New Roman", 12), bg="#F5DEB3", fg="#006400", wraplength=470, justify="left")
    title_label.pack(pady=(20, 0))

    title_label = tk.Label(frame_main, text="Для продолжения нажмите Сканировать",
                           font=("Times New Roman", 10), bg="#F5DEB3", fg="#006400", wraplength=470, justify="center")
    title_label.pack(pady=(100, 0))

    scan_button = tk.Button(frame_main, text="Сканировать", font=("Times New Roman", 18), bg="#76FF7B", fg="#006400",
                            command=show_camera_screen, width=24, height=2)
    scan_button.pack(pady=(50, 0))

    back_button = tk.Button(frame_main, text="← Назад", font=("Times New Roman", 18),
                            bg="#F5DEB3", fg="#006400", borderwidth=0, command=show_selection_screen)
    back_button.pack(pady=(90, 0))

show_title_screen()
root.mainloop()