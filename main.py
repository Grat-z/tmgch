import tkinter as tk
from PIL import Image, ImageTk


class Tamagochi:
    def __init__(self):
        self.mental = 100
        self.food = 100
        self.money = 20
        self.sleep = 100
        self.day = 0

    def __str__(self):
        return f'mental {self.mental} eda {self.food} denga {self.money} son {self.sleep} den {self.day}'
    def play10(self): #фарм менталки
        if self.mental >= 100:
            self.mental = 100
            self.sleep = self.sleep - 24
            self.food = self.food - 5
        else:
            self.mental = self.mental + 10
            self.sleep = self.sleep - 24
            self.food = self.food - 5
    def play20(self):
        if self.mental >= 100:
            self.mental = 100
            self.sleep = self.sleep - 49
            self.food = self.food - 10
        else:
            self.mental = self.mental + 20
            self.sleep = self.sleep - 49
            self.food = self.food - 10
    def play30(self):
        if self.mental >= 100:
            self.mental = 100
            self.sleep = self.sleep - 74
            self.food = self.food - 15
        else:
            self.mental = self.mental + 30
            self.sleep = self.sleep - 74
            self.food = self.food - 15

    def work6(self): #working
        if self.mental <= 20:
            self.money = self.money + 3
            self.mental = self.mental - 5
            self.sleep = self.sleep - 24
            self.food = self.food - 5
        else:
            self.money = self.money + 6
            self.mental = self.mental - 5
            self.sleep = self.sleep - 24
            self.food = self.food - 5
    def work12(self):
        if self.mental <= 20:
            self.money = self.money + 6
            self.mental = self.mental - 10
            self.sleep = self.sleep - 49
            self.food = self.food - 10
        else:
            self.money = self.money + 12
            self.mental = self.mental - 10
            self.sleep = self.sleep - 49
            self.food = self.food - 10
    def work18(self):
        if self.mental <= 20:
            self.money = self.money + 9
            self.mental = self.mental - 15
            self.sleep = self.sleep - 74
            self.food = self.food - 15
        else:
            self.money = self.money + 18
            self.mental = self.mental - 15
            self.sleep = self.sleep - 74
            self.food = self.food - 15

    def eat6(self): #покушать и потратить мани
        if self.money >= 6 and self.food <= 90:
            self.money = self.money - 6
            self.food = self.food + 10
    def eat12(self):
        if self.money >= 12 and self.food <= 82:
            self.money = self.money - 12
            self.food = self.food + 18
    def eat18(self):
        if self.money >= 18 and self.food <= 75:
            self.money = self.money - 18
            self.food = self.food + 25

    def needsleep(self): #спим и переходим на некст дей
        self.day = self.day + 1
        self.food = self.food - 5
        self.sleep = 100



class Game:
    def __init__(self, root):
        self.root = root
        self.root.title("Tamagotchi Game")
        self.root.geometry("1024x768")

        self.pet = Tamagochi()
        self.current_tab = 0

        self.tabs = []

        img1 = Image.open("1.png")
        img1 = img1.resize((1024, 768))
        self.tabs.append(ImageTk.PhotoImage(img1))

        img2 = Image.open("2.png")
        img2 = img2.resize((1024, 768))
        self.tabs.append(ImageTk.PhotoImage(img2))

        img3 = Image.open("3.png")
        img3 = img3.resize((1024, 768))
        self.tabs.append(ImageTk.PhotoImage(img3))

        img4 = Image.open("4.png")
        img4 = img4.resize((1024, 768))
        self.tabs.append(ImageTk.PhotoImage(img4))

        self.icons = []
        icon1 = Image.open("1231.png")
        icon1 = icon1.resize((50, 50))
        self.icons.append(ImageTk.PhotoImage(icon1))

        icon2 = Image.open("1232.png")
        icon2 = icon2.resize((50, 50))
        self.icons.append(ImageTk.PhotoImage(icon2))

        icon3 = Image.open("1233.png")
        icon3 = icon3.resize((50, 50))
        self.icons.append(ImageTk.PhotoImage(icon3))

        icon4 = Image.open("1234.png")
        icon4 = icon4.resize((50, 50))
        self.icons.append(ImageTk.PhotoImage(icon4))

        self.label = tk.Label(root)
        self.label.place(x=0, y=0, width=1024, height=768)

        self.status_label = tk.Label(root, text=str(self.pet), font=('Arial', 16, 'bold'),bg='#2C3E50', fg='white', padx=10, pady=10)
        self.status_label.place(relx=0.5, rely=0.05, anchor='center')

        self.action_frame = tk.Frame(root, bg='#34495E')
        self.action_frame.place(relx=0.15, rely=0.5, anchor='center')

        self.buttons_frame = tk.Frame(root, bg='#2C3E50')
        self.buttons_frame.place(relx=0.5, rely=0.95, anchor='center')

        btn1 = tk.Button(self.buttons_frame, image=self.icons[0],
                         command=lambda: self.show_tab(0),
                         bd=0, bg='#34495E', activebackground='#1ABC9C')
        btn1.pack(side="left", padx=5)

        btn2 = tk.Button(self.buttons_frame, image=self.icons[1],
                         command=lambda: self.show_tab(1),
                         bd=0, bg='#34495E', activebackground='#1ABC9C')
        btn2.pack(side="left", padx=5)

        btn3 = tk.Button(self.buttons_frame, image=self.icons[2],
                         command=lambda: self.show_tab(2),
                         bd=0, bg='#34495E', activebackground='#1ABC9C')
        btn3.pack(side="left", padx=5)

        btn4 = tk.Button(self.buttons_frame, image=self.icons[3],
                         command=lambda: self.show_tab(3),
                         bd=0, bg='#34495E', activebackground='#1ABC9C')
        btn4.pack(side="left", padx=5)

        self.show_tab(0)

    def create_action_buttons(self):
        for widget in self.action_frame.winfo_children():
            widget.destroy()

        if self.current_tab == 0:
            btn1 = tk.Button(self.action_frame, text="Play 10 min", font=('Arial', 14),
                             command=lambda: self.do_action(self.pet.play10),
                             bg='#3498DB', fg='white', padx=20, pady=10)
            btn1.pack(pady=5)

            btn2 = tk.Button(self.action_frame, text="Play 20 min", font=('Arial', 14),
                             command=lambda: self.do_action(self.pet.play20),
                             bg='#3498DB', fg='white', padx=20, pady=10)
            btn2.pack(pady=5)

            btn3 = tk.Button(self.action_frame, text="Play 30 min", font=('Arial', 14),
                             command=lambda: self.do_action(self.pet.play30),
                             bg='#3498DB', fg='white', padx=20, pady=10)
            btn3.pack(pady=5)

        if self.current_tab == 1:
            btn1 = tk.Button(self.action_frame, text="Work 6h", font=('Arial', 14),
                             command=lambda: self.do_action(self.pet.work6),
                             bg='#E67E22', fg='white', padx=20, pady=10)
            btn1.pack(pady=5)

            btn2 = tk.Button(self.action_frame, text="Work 12h", font=('Arial', 14),
                             command=lambda: self.do_action(self.pet.work12),
                             bg='#E67E22', fg='white', padx=20, pady=10)
            btn2.pack(pady=5)

            btn3 = tk.Button(self.action_frame, text="Work 18h", font=('Arial', 14),
                             command=lambda: self.do_action(self.pet.work18),
                             bg='#E67E22', fg='white', padx=20, pady=10)
            btn3.pack(pady=5)

        if self.current_tab == 2:
            btn1 = tk.Button(self.action_frame, text="Eat Small ($6)", font=('Arial', 14),
                             command=lambda: self.do_action(self.pet.eat6),
                             bg='#27AE60', fg='white', padx=20, pady=10)
            btn1.pack(pady=5)

            btn2 = tk.Button(self.action_frame, text="Eat Medium ($12)", font=('Arial', 14),
                             command=lambda: self.do_action(self.pet.eat12),
                             bg='#27AE60', fg='white', padx=20, pady=10)
            btn2.pack(pady=5)

            btn3 = tk.Button(self.action_frame, text="Eat Large ($18)", font=('Arial', 14),
                             command=lambda: self.do_action(self.pet.eat18),
                             bg='#27AE60', fg='white', padx=20, pady=10)
            btn3.pack(pady=5)

        if self.current_tab == 3:
            btn1 = tk.Button(self.action_frame, text="Go to Sleep (Next Day)", font=('Arial', 14),
                             command=lambda: self.do_action(self.pet.needsleep),
                             bg='#9B59B6', fg='white', padx=20, pady=10)
            btn1.pack(pady=5)

    def do_action(self, action):
        action()
        self.update_status()
        self.check_death()

    def check_death(self):
        if self.pet.sleep <= 0 or self.pet.food <= 0:
            self.show_death_screen("physical")
        if self.pet.mental <= 0:
            self.show_death_screen("mental")

    def show_death_screen(self, death_type):
        for widget in self.root.winfo_children():
            widget.destroy()

        if death_type == "physical":
            try:
                death_img = Image.open("y.png")
                death_img = death_img.resize((1024, 768))
                death_photo = ImageTk.PhotoImage(death_img)
            except:
                death_img = Image.new('RGB', (1024, 768), '#8B0000')
                death_photo = ImageTk.PhotoImage(death_img)
            text = "ТЫ УБИЛ ЕГО"
        else:
            try:
                death_img = Image.open("t.png")
                death_img = death_img.resize((1024, 768))
                death_photo = ImageTk.PhotoImage(death_img)
            except:
                death_img = Image.new('RGB', (1024, 768), '#2C2C54')
                death_photo = ImageTk.PhotoImage(death_img)
            text = "ОН СОШЕЛ С УМА ИЗ-ЗА ТЕБЯ"

        bg_label = tk.Label(self.root, image=death_photo)
        bg_label.image = death_photo
        bg_label.place(x=0, y=0, width=1024, height=768)

        text_label = tk.Label(self.root, text=text, font=('Arial', 48, 'bold'),
                              bg='black', fg='white')
        text_label.place(relx=0.5, rely=0.5, anchor='center')

        restart_btn = tk.Button(self.root, text="Рестарт", font=('Arial', 20, 'bold'),
                                command=self.restart_game, bg='white', fg='black',
                                padx=40, pady=20)
        restart_btn.place(relx=0.5, rely=0.7, anchor='center')

    def update_status(self):
        self.status_label.config(text=str(self.pet))

    def show_tab(self, num):
        self.current_tab = num
        self.label.config(image=self.tabs[num])
        self.create_action_buttons()

    def restart_game(self):
        self.root.destroy()
        new_root = tk.Tk()
        app = Game(new_root)
        new_root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    app = Game(root)
    root.mainloop()