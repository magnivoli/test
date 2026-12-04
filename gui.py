import tkinter as tk
from GUIPages.WelcomePage import WelcomePage
from GUIPages.LoginPage import LoginPage
from GUIPages.SignUpPage import SignUpPage
from GUIPages.MainChatPage import MainChatPage
from client import Client

class AppController(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("gonmigel - Video & Chat Application")

        window_width = 950
        window_height = 680
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        center_x = int((screen_width / 2) - (window_width / 2))
        center_y = int((screen_height / 2) - (window_height / 2))

        self.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")
        self.resizable(True, True)

        try:
            self.client = Client()
        except Exception as e:
            print("Could not connect to server:", e)
            self.client = None

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}

        for PageClass in (WelcomePage, LoginPage, SignUpPage, MainChatPage):
            page_name = PageClass.__name__
            frame = PageClass(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("WelcomePage")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()


if __name__ == "__main__":
    app = AppController()
    app.mainloop()