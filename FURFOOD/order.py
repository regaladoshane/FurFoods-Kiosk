from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.core.window import Window

# ===== 15-INCH TOUCHSCREEN SETTINGS =====
Window.size = (1366, 768)   # common 15-inch resolution
Window.resizable = False


class OrderApp(App):
    def build(self):
        root = BoxLayout(orientation='vertical')
        root.bind(size=self.update_bg, pos=self.update_bg)

        # ===== BACKGROUND =====
        with root.canvas.before:
            # Main background (#d1b89f)
            Color(0.82, 0.72, 0.62, 1)
            self.bg_main = Rectangle()

            # Top bar (#db8957)
            Color(0.86, 0.54, 0.34, 1)
            self.bg_top = Rectangle()

            # Thin upper strip (#6d3717)
            Color(0.43, 0.22, 0.09, 1)
            self.bg_upper = Rectangle()

        # ===== CONTENT AREA =====
        content = BoxLayout(
            orientation='horizontal',
            padding=(60, 120, 60, 60),  # BIG top padding so logo stays below orange bar
            spacing=60
        )

        # ===== LOGO (FORCED BELOW ORANGE BAR) =====
        logo_box = BoxLayout(
            orientation='vertical',
            padding=(0, 40, 0, 0),   # push logo DOWN further
            size_hint=(0.45, 1)
        )

        logo = Image(
            source='logo.png',
            allow_stretch=False,
            keep_ratio=True
        )

        logo_box.add_widget(logo)

        # ===== RIGHT SIDE =====
        right_box = BoxLayout(
            orientation='vertical',
            spacing=40,
            padding=(0, 0, 0, 120),  # lift content UP
            size_hint=(0.55, 1)
        )

        title = Label(
            text="FURFOODS",
            font_size=140,  # BIG for 15-inch
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, 0.6)
        )

        # ===== BIG ROUNDED START BUTTON =====
        start_btn = Button(
            text="START ORDER",
            font_size=36,
            size_hint=(None, None),
            size=(420, 130),   # BIG TOUCH BUTTON
            background_normal='',
            background_color=(0, 0, 0, 0),
            color=(0, 0, 0, 1)
        )

        with start_btn.canvas.before:
            Color(0.86, 0.54, 0.34, 1)
            start_btn.bg = RoundedRectangle(
                size=start_btn.size,
                pos=start_btn.pos,
                radius=[50]
            )

        def update_button(instance, value):
            instance.bg.size = instance.size
            instance.bg.pos = instance.pos

        start_btn.bind(pos=update_button, size=update_button)
        start_btn.bind(on_press=self.start_order)

        right_box.add_widget(title)
        right_box.add_widget(start_btn)

        content.add_widget(logo_box)
        content.add_widget(right_box)

        root.add_widget(content)
        return root

    # ===== BACKGROUND UPDATE =====
    def update_bg(self, instance, value):
        w, h = instance.size
        x, y = instance.pos

        self.bg_main.size = (w, h)
        self.bg_main.pos = (x, y)

        self.bg_top.size = (w, h * 0.18)
        self.bg_top.pos = (x, y + h * 0.82)

        self.bg_upper.size = (w, h * 0.06)
        self.bg_upper.pos = (x, y + h * 0.94)

    def start_order(self, instance):
        print("Start Order pressed")


OrderApp().run()
