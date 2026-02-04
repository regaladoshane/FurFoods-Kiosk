from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class OrderApp(App):
    def build(self):
        self.total_price = 0
        self.order_items = []
        self.previous_food_type = None

        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        self.title_label = Label(text="FurFoods", font_size=30)
        self.layout.add_widget(self.title_label)

        self.show_start_button()
        return self.layout

    # ---------------- START PAGE ----------------
    def show_start_button(self, *args):
        self.layout.clear_widgets()
        self.layout.add_widget(self.title_label)

        start_btn = Button(text="Start Order", font_size=25)
        start_btn.bind(on_press=self.show_food_choices)
        self.layout.add_widget(start_btn)

    # ---------------- FOOD CHOICES ----------------
    def show_food_choices(self, *args):
        self.layout.clear_widgets()
        self.layout.add_widget(self.title_label)

        foods = [
            ("Adult Dog Food", "adult_dog"),
            ("Puppy Dog Food", "puppy_dog"),
            ("Adult Cat Food", "adult_cat"),
            ("Kitten Cat Food", "kitten_cat"),
        ]

        for food_name, food_type in foods:
            btn = Button(text=food_name, font_size=25)
            btn.bind(on_press=lambda x, f=food_type: self.show_kilo_options(f))
            self.layout.add_widget(btn)

    # ---------------- KILO OPTIONS ----------------
    def show_kilo_options(self, food_type):
        self.previous_food_type = food_type

        self.layout.clear_widgets()
        self.layout.add_widget(self.title_label)

        prices = {
            "adult_dog": {"1 kg - ₱100": 100, "3 kg - ₱280": 280, "5 kg - ₱450": 450},
            "puppy_dog": {"1 kg - ₱120": 120, "3 kg - ₱330": 330, "5 kg - ₱500": 500},
            "adult_cat": {"1 kg - ₱90": 90, "3 kg - ₱250": 250, "5 kg - ₱420": 420},
            "kitten_cat": {"1 kg - ₱110": 110, "3 kg - ₱300": 300, "5 kg - ₱480": 480},
        }

        for text, price in prices[food_type].items():
            btn = Button(text=text, font_size=25)
            btn.bind(on_press=lambda x, t=text, p=price: self.add_food(t, p))
            self.layout.add_widget(btn)

        back_btn = Button(text="⬅ Back", font_size=20)
        back_btn.bind(on_press=self.show_food_choices)
        self.layout.add_widget(back_btn)

    # ---------------- ADD FOOD ----------------
    def add_food(self, item_text, price):
        self.order_items.append(item_text)
        self.total_price += price
        self.show_summary()

    # ---------------- ORDER SUMMARY ----------------
    def show_summary(self):
        self.layout.clear_widgets()
        self.layout.add_widget(self.title_label)

        self.layout.add_widget(Label(text="Order Summary", font_size=25))

        for item in self.order_items:
            self.layout.add_widget(Label(text=item, font_size=18))

        self.layout.add_widget(Label(
            text=f"Total Price: ₱{self.total_price}",
            font_size=22
        ))

        pay_btn = Button(text="Pay Now", font_size=22)
        pay_btn.bind(on_press=self.pay_now)

        back_btn = Button(text="⬅ Back", font_size=20)
        back_btn.bind(on_press=lambda x: self.show_kilo_options(self.previous_food_type))

        cancel_btn = Button(text="Cancel Order", font_size=20)
        cancel_btn.bind(on_press=self.cancel_order)

        self.layout.add_widget(pay_btn)
        self.layout.add_widget(back_btn)
        self.layout.add_widget(cancel_btn)

    # ---------------- PAY NOW ----------------
    def pay_now(self, instance):
        print("Proceeding to payment...")
        print("Total:", self.total_price)

    # ---------------- CANCEL ----------------
    def cancel_order(self, instance):
        self.total_price = 0
        self.order_items.clear()
        self.show_start_button()


OrderApp().run()
