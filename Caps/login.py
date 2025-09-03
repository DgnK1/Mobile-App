from kivy.lang import Builder
from kivymd.app import MDApp

class MainApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Royalblue"
        self.theme_cls.theme_style = "Dark"
        return Builder.load_file("login.kv")
    def logger(self):
        self.root.ids.welcome_label.text = f'Welcome {self.root.ids.user.text}!'
    def clear(self):
        self.root.ids.label.text = "Welcome"
        self.root.ids.label.user = ""
        self.root.ids.label.password = ""
        
    
MainApp().run()