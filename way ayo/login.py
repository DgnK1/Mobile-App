from kivymd.app import MDApp
from kivy.lang import Builder


class LoginApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Royalblue"
        self.theme_cls.theme_style = "Dark"
        return Builder.load_file("login.kv")  # loads kv file
        

if __name__ == "__main__":
    LoginApp().run()
