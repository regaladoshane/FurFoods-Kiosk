from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.gridlayout import GridLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, RoundedRectangle, Ellipse, Line
from kivy.core.window import Window

# ===== KIOSK SETTINGS =====
Window.size = (1366, 768)
Window.resizable = False

# FOOD NAME MAP
FOOD_NAMES = {
    "adult_dog": "ADULT DOG FOOD",
    "puppy_dog": "PUPPY DOG FOOD",
    "adult_cat": "ADULT CAT FOOD",
    "kitten_cat": "KITTEN CAT FOOD",
}

FOOD_IMAGES = {
    "adult_dog": "adult_dog.jpg",
    "puppy_dog": "puppy_dog.jpg",
    "adult_cat": "adult_cat.jpg",
    "kitten_cat": "kitten_cat.jpg",
}

def get_food_image(food_type):
    return FOOD_IMAGES.get(food_type, "adult_dog.jpg")


PRICE_MAP = {
    "¼ kg": 45,
    "½ kg": 80,
    "¾ kg": 115,
    "1 kg": 150,
    "1¼ kg": 185,
    "1½ kg": 220,
    "1¾ kg": 255,
    "2 kg": 290,
    "2¼ kg": 325,
    "2½ kg": 360,
    "2¾ kg": 395,
    "3 kg": 430,
}


class OrderApp(App):

    def build(self):
        self.root = BoxLayout(orientation='vertical')
        self.show_home()
        return self.root

    # ================= HOME SCREEN =================
    def show_home(self, *args):
        self.root.clear_widgets()

        layout = BoxLayout(orientation='vertical')
        layout.bind(size=self.update_bg, pos=self.update_bg)

        with layout.canvas.before:
            Color(0.82, 0.72, 0.62, 1)
            self.bg_main = Rectangle()

            Color(0.86, 0.54, 0.34, 1)
            self.bg_top = Rectangle()

            Color(0.43, 0.22, 0.09, 1)
            self.bg_upper = Rectangle()

        content = BoxLayout(
            orientation='horizontal',
            padding=(60, 140, 60, 60),
            spacing=60
        )

        logo_box = BoxLayout(
            orientation='vertical',
            padding=(0, 40, 0, 0),
            size_hint=(0.45, 1)
        )
        logo_box.add_widget(Image(source='logo.png', keep_ratio=True))
        content.add_widget(logo_box)

        right = BoxLayout(
            orientation='vertical',
            spacing=40,
            padding=(0, 0, 0, 120),
            size_hint=(0.55, 1)
        )

        title = Label(
            text="FURFOODS",
            font_size=140,
            bold=True,
            color=(0, 0, 0, 1)
        )

        start_btn = Button(
            text="START ORDER",
            font_size=36,
            size_hint=(None, None),
            size=(420, 130),
            background_color=(0, 0, 0, 0)
        )

        with start_btn.canvas.before:
            Color(0.86, 0.54, 0.34, 1)
            start_btn.bg = RoundedRectangle(radius=[50])

        start_btn.bind(size=self.update_btn, pos=self.update_btn)
        start_btn.bind(on_press=self.show_food_choices)

        right.add_widget(title)
        right.add_widget(start_btn)
        content.add_widget(right)

        layout.add_widget(content)
        self.root.add_widget(layout)

    def show_food_choices(self, *args):
        self.root.clear_widgets()

        # Outer container with beige border
        outer = BoxLayout(orientation='vertical', padding=15)
        outer.bind(size=self.update_outer_bg, pos=self.update_outer_bg)
        
        with outer.canvas.before:
            Color(0.82, 0.72, 0.62, 1)  # Beige border
            self.outer_bg = Rectangle()

        # Main container with grey background
        main = BoxLayout(orientation='vertical', padding=0, spacing=0)
        main.bind(size=self.update_gray_bg, pos=self.update_gray_bg)

        with main.canvas.before:
            Color(0.5, 0.5, 0.5, 1)  # Medium grey background
            self.gray_bg = Rectangle()

        # HEADER SECTION
        header = BoxLayout(orientation='horizontal', size_hint=(1, 0.18), padding=(30, 0, 30, 0))
        header.bind(size=self.update_header_bg, pos=self.update_header_bg)
        
        with header.canvas.before:
            # Dark brown top strip
            Color(0.27, 0.18, 0.12, 1)  # Dark chocolate brown
            self.header_top_strip = Rectangle()
            
            # Brown header background
            Color(0.63, 0.32, 0.18, 1)  # Brown (#A0522D)
            self.header_bg = Rectangle()

        # Logo image
        logo_container = BoxLayout(size_hint=(None, 1), width=80, padding=(0, 10, 0, 10))
        logo_image = Image(
            source='logo.png',
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(1, 1)
        )
        logo_container.add_widget(logo_image)
        header.add_widget(logo_container)

        # FURFOODS title
        title_label = Label(
            text="FURFOODS",
            font_size=60,
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, 1)
        )
        header.add_widget(title_label)

        main.add_widget(header)
        
        # Purple separator line below header
        purple_separator = Widget(size_hint=(1, None), height=3)
        purple_separator.bind(size=self.update_purple_line, pos=self.update_purple_line)
        
        with purple_separator.canvas.before:
            Color(0.5, 0.0, 0.5, 1)  # Purple
            self.purple_line = Rectangle()
        
        main.add_widget(purple_separator)

        # CONTENT AREA with product categories
        content_area = BoxLayout(orientation='vertical', padding=(40, 40, 40, 40), spacing=30)
        
        # Grid for categories
        grid = GridLayout(cols=4, spacing=40, size_hint=(1, 1))

        foods = [
            ("ADULT DOG FOOD", "adult_dog.jpg", "adult_dog"),
            ("PUPPY DOG FOOD", "puppy_dog.jpg", "puppy_dog"),
            ("ADULT CAT FOOD", "adult_cat.jpg", "adult_cat"),
            ("KITTEN CAT FOOD", "kitten_cat.jpg", "kitten_cat"),
        ]

        for name, img, food_type in foods:
            category_box = BoxLayout(orientation='vertical', spacing=15)
            
            # Category title above the card
            title = Label(
                text=name,
                font_size=20,
                bold=True,
                color=(0, 0, 0, 1),
                size_hint=(1, None),
                height=30
            )
            category_box.add_widget(title)
            
            # Image card container - use FloatLayout to layer image and button
            card_container = FloatLayout()
            card_container.bind(size=self.update_card_with_shadow, pos=self.update_card_with_shadow)
            
            with card_container.canvas.before:
                # Shadow effect (offset slightly)
                Color(0.3, 0.3, 0.3, 0.3)
                card_container.shadow = RoundedRectangle(radius=[20])
                # White card background
                Color(1, 1, 1, 1)
                card_container.bg = RoundedRectangle(radius=[20])
            
            # Image inside card with padding
            image = Image(
                source=img,
                allow_stretch=True,
                keep_ratio=True,
                size_hint=(0.9, 0.9),
                pos_hint={'center_x': 0.5, 'center_y': 0.5}
            )
            
            # Clickable button overlay (transparent, covers entire card)
            btn = Button(
                background_color=(0, 0, 0, 0),
                size_hint=(1, 1),
                pos_hint={'x': 0, 'y': 0}
            )
            btn.bind(on_press=lambda x, f=food_type: self.show_kilo_options(f))
            
            card_container.add_widget(image)
            card_container.add_widget(btn)  # Button on top for click handling
            category_box.add_widget(card_container)
            
            grid.add_widget(category_box)

        content_area.add_widget(grid)
        
        # BACK button in bottom-right
        back_container = AnchorLayout(anchor_x='right', anchor_y='bottom', size_hint=(1, None), height=80)
        
        back_btn = Button(
            text="BACK",
            size_hint=(None, None),
            size=(160, 65),
            font_size=24,
            bold=True,
            background_color=(0, 0, 0, 0),
            color=(0, 0, 0, 1)
        )
        back_btn.bind(on_press=self.show_home)
        back_btn.bind(size=self.update_back_btn, pos=self.update_back_btn)
        
        with back_btn.canvas.before:
            # Shadow
            Color(0.3, 0.3, 0.3, 0.3)
            back_btn.shadow = RoundedRectangle(radius=[10])
            # Light grey background
            Color(0.85, 0.85, 0.85, 1)
            back_btn.bg = RoundedRectangle(radius=[10])
        
        back_container.add_widget(back_btn)
        content_area.add_widget(back_container)
        
        main.add_widget(content_area)
        outer.add_widget(main)
        self.root.add_widget(outer)

    # ================= KILO OPTIONS =================
    def show_kilo_options(self, food_type):
        self.root.clear_widgets()
        food_name = FOOD_NAMES.get(food_type, "FOOD")

        main = BoxLayout(orientation='vertical', padding=25, spacing=20)
        main.bind(size=self.update_gray_bg, pos=self.update_gray_bg)

        with main.canvas.before:
            Color(0.6, 0.6, 0.6, 1)
            self.gray_bg = Rectangle()

        # TOP BAR
        top = BoxLayout(size_hint=(1, 0.12))
        with top.canvas.before:
            Color(0.86, 0.54, 0.34, 1)
            self.top_bg = Rectangle()
        top.bind(size=lambda i, v: setattr(self.top_bg, 'size', i.size),
                 pos=lambda i, v: setattr(self.top_bg, 'pos', i.pos))

        top.add_widget(Label(text="FURFOODS", font_size=36, bold=True))
        main.add_widget(top)

        # CARD
        card = BoxLayout(orientation='vertical', padding=25, spacing=20, size_hint=(1, 0.75))
        with card.canvas.before:
            Color(0.7, 0.7, 0.7, 1)
            card.bg = RoundedRectangle(radius=[30])
        card.bind(size=self.update_card, pos=self.update_card)

        card.add_widget(Label(
            text=food_name,
            font_size=28,
            bold=True,
            size_hint=(1, 0.15),
            halign="left",
            valign="middle"
        ))

        grid = GridLayout(cols=4, spacing=20, size_hint=(1, 0.7))

        kilos = [
            ("₱45",  "¼ kg"),
            ("₱80",  "½ kg"),
            ("₱115", "¾ kg"),
            ("₱150", "1 kg"),
            ("₱185", "1¼ kg"),
            ("₱220", "1½ kg"),
            ("₱255", "1¾ kg"),
            ("₱290", "2 kg"),
            ("₱325", "2¼ kg"),
            ("₱360", "2½ kg"),
            ("₱395", "2¾ kg"),
            ("₱430", "3 kg"),
        ]

        for price, kilo in kilos:
            box = BoxLayout(orientation='vertical', spacing=10)

            price_lbl = Label(text=price, font_size=18)
            btn = Button(text=kilo, font_size=20, size_hint=(1, None), height=70,
                         background_color=(0, 0, 0, 0))

            with btn.canvas.before:
                Color(0.1, 0.8, 0.3, 1)
                btn.bg = RoundedRectangle(radius=[35])
            btn.bind(size=self.update_btn, pos=self.update_btn)
            # Bind button to show order summary with selected kilo and price
            btn.bind(on_press=lambda x, ft=food_type, k=kilo, p=price: self.show_order_summary(ft, k, p))

            box.add_widget(price_lbl)
            box.add_widget(btn)
            grid.add_widget(box)

        card.add_widget(grid)
        main.add_widget(card)

        bottom = BoxLayout(size_hint=(1, 0.13), spacing=15)
        back_btn = Button(text="BACK", size_hint=(None, None), size=(160, 60))
        back_btn.bind(on_press=self.show_food_choices)

        cancel_btn = Button(text="CANCEL", size_hint=(None, None), size=(160, 60))
        cancel_btn.bind(on_press=self.show_home)

        bottom.add_widget(Label())
        bottom.add_widget(back_btn)
        bottom.add_widget(cancel_btn)

        main.add_widget(bottom)
        self.root.add_widget(main)

    # ================= ORDER SUMMARY =================
    def show_order_summary(self, food_type, kilo, price):
        self.root.clear_widgets()
        food_name = FOOD_NAMES.get(food_type, "FOOD")
        # Use the same image mapping as food selection page
        food_image = get_food_image(food_type)
        
        # Outer container with beige border
        outer = BoxLayout(orientation='vertical', padding=15)
        outer.bind(size=self.update_outer_bg, pos=self.update_outer_bg)
        
        with outer.canvas.before:
            Color(0.82, 0.72, 0.62, 1)  # Beige border
            self.outer_bg = Rectangle()

        # Main container with greyish-brown background
        main = BoxLayout(orientation='vertical', padding=0, spacing=0)
        main.bind(size=self.update_summary_bg, pos=self.update_summary_bg)

        with main.canvas.before:
            Color(0.55, 0.5, 0.45, 1)  # Greyish-brown background
            self.summary_bg = Rectangle()

        # HEADER SECTION
        header = BoxLayout(orientation='horizontal', size_hint=(1, 0.15), padding=(30, 0, 30, 0))
        header.bind(size=self.update_summary_header_bg, pos=self.update_summary_header_bg)
        
        with header.canvas.before:
            # Dark brown header background
            Color(0.27, 0.18, 0.12, 1)  # Dark chocolate brown
            self.summary_header_bg = Rectangle()

        # Paw print logo (circular icon) - dark brown with white paw print
        logo_container = BoxLayout(size_hint=(None, 1), width=80, padding=(0, 10, 0, 10))
        logo_widget = Widget(size_hint=(1, 1))
        logo_widget.bind(size=self.update_summary_logo, pos=self.update_summary_logo)
        
        with logo_widget.canvas:
            # Dark brown circle background
            Color(0.27, 0.18, 0.12, 1)
            logo_widget.circle = Ellipse()
            # White paw print (simplified - 5 circles for pads)
            Color(1, 1, 1, 1)
            logo_widget.paw_pads = []
            for _ in range(5):
                logo_widget.paw_pads.append(Ellipse())
        
        logo_container.add_widget(logo_widget)
        header.add_widget(logo_container)

        # FURFOODS title
        title_label = Label(
            text="FURFOODS",
            font_size=50,
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, 1)
        )
        header.add_widget(title_label)

        main.add_widget(header)

        # CONTENT AREA
        content_area = BoxLayout(orientation='vertical', padding=(50, 40, 50, 40), spacing=30)
        
        # Order Summary title
        summary_title = Label(
            text="Order Summary",
            font_size=42,
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, None),
            height=60
        )
        content_area.add_widget(summary_title)

        # Product info section
        product_section = BoxLayout(orientation='horizontal', spacing=30, size_hint=(1, None), height=200)
        
        # Product name on left
        product_name_label = Label(
            text=food_name,
            font_size=28,
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(0.4, 1),
            halign='center',
            valign='middle'
        )
        product_name_label.bind(texture_size=product_name_label.setter('size'))
        product_section.add_widget(product_name_label)
        
        # Product image
        image_container = BoxLayout(orientation='vertical', padding=5, size_hint=(None, None), size=(180, 180))
        image_container.bind(size=self.update_image_card, pos=self.update_image_card)
        
        with image_container.canvas.before:
            Color(1, 1, 1, 1)  # White background
            image_container.bg = RoundedRectangle(radius=[15])
        
        product_image = Image(
            source=food_image,
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(1, 1)
        )
        image_container.add_widget(product_image)
        product_section.add_widget(image_container)
        
        # Quantity and price on right
        quantity_price_label = Label(
            text=f"1X {kilo} = ₱{price}",
            font_size=32,
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(0.4, 1),
            halign='left',
            valign='middle'
        )
        quantity_price_label.bind(texture_size=quantity_price_label.setter('size'))
        product_section.add_widget(quantity_price_label)
        
        content_area.add_widget(product_section)
        
        # PAY NOW button
        pay_now_container = AnchorLayout(anchor_x='right', anchor_y='top', size_hint=(1, None), height=100)
        pay_now_btn = Button(
            text="PAY NOW",
            size_hint=(None, None),
            size=(250, 80),
            font_size=28,
            bold=True,
            background_color=(0, 0, 0, 0),
            color=(1, 1, 1, 1)
        )
        pay_now_btn.bind(size=self.update_pay_btn, pos=self.update_pay_btn)
        pay_now_btn.bind(on_press=lambda x: print(f"Payment: {food_name} - {kilo} - ₱{price}"))
        
        with pay_now_btn.canvas.before:
            Color(0.86, 0.54, 0.34, 1)  # Orange-brown
            pay_now_btn.bg = RoundedRectangle(radius=[15])
        
        pay_now_container.add_widget(pay_now_btn)
        content_area.add_widget(pay_now_container)
        
        # BACK and CANCEL buttons at bottom
        bottom_buttons = AnchorLayout(anchor_x='right', anchor_y='bottom', size_hint=(1, None), height=80)
        buttons_box = BoxLayout(orientation='horizontal', spacing=15, size_hint=(None, None), size=(350, 65))
        
        back_btn = Button(
            text="BACK",
            size_hint=(None, None),
            size=(160, 65),
            font_size=22,
            bold=True,
            background_color=(0, 0, 0, 0),
            color=(0, 0, 0, 1)
        )
        back_btn.bind(size=self.update_back_btn, pos=self.update_back_btn)
        back_btn.bind(on_press=lambda x: self.show_kilo_options(food_type))
        
        with back_btn.canvas.before:
            Color(0.85, 0.85, 0.85, 1)  # Light tan
            back_btn.bg = RoundedRectangle(radius=[10])
        
        cancel_btn = Button(
            text="CANCEL",
            size_hint=(None, None),
            size=(160, 65),
            font_size=22,
            bold=True,
            background_color=(0, 0, 0, 0),
            color=(0, 0, 0, 1)
        )
        cancel_btn.bind(size=self.update_cancel_btn, pos=self.update_cancel_btn)
        cancel_btn.bind(on_press=self.show_home)
        
        with cancel_btn.canvas.before:
            Color(0.85, 0.85, 0.85, 1)  # Light tan
            cancel_btn.bg = RoundedRectangle(radius=[10])
        
        buttons_box.add_widget(back_btn)
        buttons_box.add_widget(cancel_btn)
        bottom_buttons.add_widget(buttons_box)
        content_area.add_widget(bottom_buttons)
        
        main.add_widget(content_area)
        outer.add_widget(main)
        self.root.add_widget(outer)

    # ================= HELPERS =================
    def update_bg(self, instance, value):
        w, h = instance.size
        x, y = instance.pos
        self.bg_main.size = (w, h)
        self.bg_main.pos = (x, y)
        self.bg_top.size = (w, h * 0.18)
        self.bg_top.pos = (x, y + h * 0.82)
        self.bg_upper.size = (w, h * 0.06)
        self.bg_upper.pos = (x, y + h * 0.94)

    def update_outer_bg(self, instance, value):
        self.outer_bg.size = instance.size
        self.outer_bg.pos = instance.pos

    def update_gray_bg(self, instance, value):
        self.gray_bg.size = instance.size
        self.gray_bg.pos = instance.pos

    def update_header_bg(self, instance, value):
        w, h = instance.size
        x, y = instance.pos
        # Dark brown top strip (about 5-10px high)
        strip_height = min(10, h * 0.08)
        self.header_top_strip.size = (w, strip_height)
        self.header_top_strip.pos = (x, y + h - strip_height)
        # Brown header background
        self.header_bg.size = (w, h - strip_height)
        self.header_bg.pos = (x, y)

    def update_purple_line(self, instance, value):
        self.purple_line.size = instance.size
        self.purple_line.pos = instance.pos

    def update_logo(self, instance, value):
        w, h = instance.size
        x, y = instance.pos
        # Center the circle
        size = min(w, h) * 0.8
        cx = x + w / 2
        cy = y + h / 2
        # White circle background
        instance.circle.pos = (cx - size/2, cy - size/2)
        instance.circle.size = (size, size)
        # Black outline (slightly larger)
        outline_size = size + 2
        instance.outline_circle.pos = (cx - outline_size/2, cy - outline_size/2)
        instance.outline_circle.size = (outline_size, outline_size)
        # Paw print pads (simplified design)
        pad_size = size * 0.15
        main_pad_size = size * 0.25
        # Main pad (center bottom)
        if len(instance.paw_pads) > 0:
            instance.paw_pads[0].pos = (cx - main_pad_size/2, cy - size*0.15)
            instance.paw_pads[0].size = (main_pad_size, main_pad_size)
        # Top pads (4 small circles arranged in arc)
        if len(instance.paw_pads) >= 5:
            angles = [-20, -7, 7, 20]  # Spread angles
            for i in range(1, 5):
                px = cx + size * 0.25 * (angles[i-1] / 20)
                py = cy + size * 0.2
                instance.paw_pads[i].pos = (px - pad_size/2, py - pad_size/2)
                instance.paw_pads[i].size = (pad_size, pad_size)

    def update_card_with_shadow(self, instance, value):
        w, h = instance.size
        x, y = instance.pos
        # Shadow (offset down and right)
        shadow_offset = 5
        if hasattr(instance, 'shadow'):
            instance.shadow.pos = (x + shadow_offset, y - shadow_offset)
            instance.shadow.size = (w, h)
        # Card background
        if hasattr(instance, 'bg'):
            instance.bg.pos = (x, y)
            instance.bg.size = (w, h)

    def update_back_btn(self, instance, value):
        w, h = instance.size
        x, y = instance.pos
        # Shadow (offset down and right)
        shadow_offset = 3
        if hasattr(instance, 'shadow'):
            instance.shadow.pos = (x + shadow_offset, y - shadow_offset)
            instance.shadow.size = (w, h)
        # Button background
        if hasattr(instance, 'bg'):
            instance.bg.pos = (x, y)
            instance.bg.size = (w, h)

    def update_btn(self, instance, value):
        instance.bg.size = instance.size
        instance.bg.pos = instance.pos

    def update_card(self, instance, value):
        instance.bg.size = instance.size
        instance.bg.pos = instance.pos

    def update_summary_bg(self, instance, value):
        self.summary_bg.size = instance.size
        self.summary_bg.pos = instance.pos

    def update_image_card(self, instance, value):
        if hasattr(instance, 'bg'):
            instance.bg.size = instance.size
            instance.bg.pos = instance.pos

    def update_pay_btn(self, instance, value):
        if hasattr(instance, 'bg'):
            instance.bg.size = instance.size
            instance.bg.pos = instance.pos

    def update_cancel_btn(self, instance, value):
        if hasattr(instance, 'bg'):
            instance.bg.size = instance.size
            instance.bg.pos = instance.pos

    def update_summary_header_bg(self, instance, value):
        self.summary_header_bg.size = instance.size
        self.summary_header_bg.pos = instance.pos

    def update_summary_logo(self, instance, value):
        w, h = instance.size
        x, y = instance.pos
        # Center the circle
        size = min(w, h) * 0.8
        cx = x + w / 2
        cy = y + h / 2
        # Dark brown circle background
        instance.circle.pos = (cx - size/2, cy - size/2)
        instance.circle.size = (size, size)
        # White paw print pads (simplified design)
        pad_size = size * 0.15
        main_pad_size = size * 0.25
        # Main pad (center bottom)
        if len(instance.paw_pads) > 0:
            instance.paw_pads[0].pos = (cx - main_pad_size/2, cy - size*0.15)
            instance.paw_pads[0].size = (main_pad_size, main_pad_size)
        # Top pads (4 small circles arranged in arc)
        if len(instance.paw_pads) >= 5:
            angles = [-20, -7, 7, 20]  # Spread angles
            for i in range(1, 5):
                px = cx + size * 0.25 * (angles[i-1] / 20)
                py = cy + size * 0.2
                instance.paw_pads[i].pos = (px - pad_size/2, py - pad_size/2)
                instance.paw_pads[i].size = (pad_size, pad_size)


OrderApp().run()
