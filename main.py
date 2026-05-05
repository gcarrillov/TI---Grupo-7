# -----------------------------------------------------------
# Mobile Application logic
#
# (C) 2020 Sandra VS Nair, Trivandrum
# email sandravsnair@gmail.com
# -----------------------------------------------------------

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager,Screen
from kivy.uix.image import Image
from kivy.uix.behaviors import ButtonBehavior

from json.decoder import JSONDecodeError
from datetime import datetime
import json, glob, random
from pathlib import Path

#For button-hover feature.
from hoverable import HoverBehavior

#Loading the kivy file.
Builder.load_file("design.kv")

def load_users_data():
    try:
        with open("users.json", encoding="utf8") as file:
            content = file.read().strip()
    except FileNotFoundError:
        return {}

    if not content:
        return {}

    try:
        users = json.loads(content)
    except JSONDecodeError:
        decoder = json.JSONDecoder()
        merged_users = {}
        index = 0

        while index < len(content):
            while index < len(content) and content[index].isspace():
                index += 1

            if index >= len(content):
                break

            obj, index = decoder.raw_decode(content, index)
            if isinstance(obj, dict):
                merged_users.update(obj)

        if not merged_users:
            raise

        users = merged_users

    if not isinstance(users, dict):
        raise ValueError("users.json must contain an object")

    return users

def save_users_data(users):
    with open("users.json", "w", encoding="utf8") as file:
        json.dump(users, file, ensure_ascii=False, indent=2)

class LoginScreen(Screen):
    def sign_up(self):
        self.manager.current="sign_up_screen"
    def login(self,uname,pwd):
        users = load_users_data()
        if uname in users and users[uname]['password']==pwd:
            self.manager.current="login_success"
        else:
            self.ids.login_wrong.text='Invalid username or password'
                    
        
class LoginSuccessScreen(Screen):
    def logout(self):
        self.manager.transition.direction='right'
        self.manager.current="login_screen"
    # def display_quote(self,feel):
    #     feel=feel.lower()
    #     available_feelings=glob.glob("files/*txt")
    #
    #     available_feelings=[Path(filename).stem for filename in available_feelings]
    #
    #     if feel in available_feelings:
    #         with open(f"files/{feel}.txt",encoding="utf8") as file:
    #             quotes=file.readlines()
    #         self.ids.quote.text=random.choice(quotes)
    #     else:
    #         self.ids.quote.text="Try another feeling"

    def set_results(self, winning_day="Sin definir", winning_hour="Sin definir", votes=0, total_votes=0):
        self.ids.result_title.text = "Resultado final de la votacion"
        self.ids.result_winner.text = f"Opcion ganadora: {winning_day} a las {winning_hour}"
        self.ids.result_votes.text = f"Votos de la opcion ganadora: {votes}"
        self.ids.result_total.text = f"Total de votos registrados: {total_votes}"

    def on_pre_enter(self, *args):
        self.set_results()
                 
        
class SignupScreen(Screen):
    def add_user(self,uname,pwd):
        users = load_users_data()
        users[uname]={'username':uname,'password':pwd,
                         'created':datetime.now().strftime("%Y-%m-%d %H-%M-%S")}
        save_users_data(users)
        self.manager.current="sign_up_success"
        
class SignupSuccessScreen(Screen):
    def login_page(self):
        self.manager.transition.direction='right'
        self.manager.current="login_screen"

class ImageButton(ButtonBehavior,HoverBehavior,Image):
    pass
    
class RootWidget(ScreenManager):
    pass

class MainApp(App):
    def build(self):
        return RootWidget()
    
if __name__=="__main__":
    MainApp().run()
