from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

total_price = 0


def add_food(price):
    global total_price
    total_price += price
    print("Total:", total_price)


class OrderApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        self.title_label = Label(text="FurFoods", font_size=30)
        self.layout.add_widget(self.title_label)

        self.show_start_button()
        return self.layout

    def show_start_button(self):
        self.layout.clear_widgets()
        self.layout.add_widget(self.title_label)

        start_btn = Button(text="Start Order", font_size=25)
        start_btn.bind(on_press=self.show_food_choices)
        self.layout.add_widget(start_btn)

    def show_food_choices(self, instance):
        self.layout.clear_widgets()
        self.layout.add_widget(self.title_label)

        foods = [
            ("Adult Dog Food", self.show_kilo_options, "adult_dog"),
            ("Puppy Dog Food", self.show_kilo_options, "puppy_dog"),
            ("Adult Cat Food", self.show_kilo_options, "adult_cat"),
            ("Kitten Cat Food", self.show_kilo_options, "kitten_cat"),
        ]

        for food_name, callback, food_type in foods:
            btn = Button(text=food_name, font_size=25)
            btn.bind(on_press=lambda x, f=food_type: callback(f))
            self.layout.add_widget(btn)

    def show_kilo_options(self, food_type):
        self.layout.clear_widgets()
        self.layout.add_widget(self.title_label)

        prices = {
            "adult_dog": {
                "1 kg - ₱100": 100,
                "3 kg - ₱280": 280,
                "5 kg - ₱450": 450,
            },
            "puppy_dog": {
                "1 kg - ₱120": 120,
                "3 kg - ₱330": 330,
                "5 kg - ₱500": 500,
            },
            "adult_cat": {
                "1 kg - ₱90": 90,
                "3 kg - ₱250": 250,
                "5 kg - ₱420": 420,
            },
            "kitten_cat": {
                "1 kg - ₱110": 110,
                "3 kg - ₱300": 300,
                "5 kg - ₱480": 480,
            },
        }

        for text, price in prices[food_type].items():
            btn = Button(text=text, font_size=25)
            btn.bind(on_press=lambda x, p=price: add_food(p))
            self.layout.add_widget(btn)

        back_btn = Button(text="⬅ Back", font_size=20)
        back_btn.bind(on_press=self.show_food_choices)
        self.layout.add_widget(back_btn)


OrderApp().run()
