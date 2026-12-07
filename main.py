"""Sudan Astro and Space - الهيكل الأساسي (الخطوة 1)"""
import os

from kivy.app import App
from kivy.core.text import LabelBase
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import FadeTransition, Screen, ScreenManager

# ---------- دعم العربية ----------
try:
    import arabic_reshaper
    from bidi.algorithm import get_display

    def ar(text):
        return get_display(arabic_reshaper.reshape(text))
except Exception:
    def ar(text):
        return text

BASE = os.path.dirname(os.path.abspath(__file__))
FONT_PATH = os.path.join(BASE, "assets", "fonts", "Arabic.ttf")
FONT = "Roboto"
if os.path.exists(FONT_PATH):
    LabelBase.register(name="Arabic", fn_regular=FONT_PATH)
    FONT = "Arabic"

Window.clearcolor = (0.04, 0.06, 0.13, 1)

# ---------- الأقسام ----------
SECTIONS = [
    ("sky", "مرصد السماء", "الكواكب والقمر وأوقات الشروق والغروب"),
    ("iss", "محطة الفضاء", "موقع المحطة ومتى تعبر فوق مدينتك"),
    ("events", "أحداث فلكية", "الخسوف والكسوف والشهب والاقترانات"),
    ("quiz", "اختبار فلكي", "أسئلة تعليمية ونقاط"),
]


def make_label(text, size=18, height=None, **kw):
    lbl = Label(text=ar(text), font_name=FONT, font_size=sp(size),
                halign="center", valign="middle", **kw)
    lbl.bind(size=lambda w, s: setattr(w, "text_size", s))
    if height:
        lbl.size_hint_y = None
        lbl.height = dp(height)
    return lbl


def make_button(text, on_release, height=64):
    btn = Button(text=ar(text), font_name=FONT, font_size=sp(20),
                 size_hint_y=None, height=dp(height),
                 background_normal="", background_color=(0.12, 0.2, 0.42, 1))
    btn.bind(on_release=on_release)
    return btn


class HomeScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(14))
        root.add_widget(make_label("Sudan Astro and Space", size=28, height=80))
        root.add_widget(make_label("رفيقك في عالم الفلك والفضاء", size=16, height=36))
        for name, title, _ in SECTIONS:
            root.add_widget(make_button(
                title, lambda *_, n=name: App.get_running_app().go(n)))
        root.add_widget(BoxLayout())  # فراغ
        self.add_widget(root)


class SectionScreen(Screen):
    """شاشة مؤقتة لكل قسم - نستبدلها بالقسم الحقيقي في الخطوات الجاية."""

    def __init__(self, title, note, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(14))
        root.add_widget(make_label(title, size=28, height=70))
        root.add_widget(make_label(note, size=18))
        root.add_widget(make_label("قريبًا...", size=16, height=40))
        root.add_widget(make_button(
            "رجوع", lambda *_: App.get_running_app().go("home"), height=56))
        self.add_widget(root)


class SudanAstroApp(App):
    title = "Sudan Astro and Space"

    def build(self):
        self.sm = ScreenManager(transition=FadeTransition(duration=0.15))
        self.sm.add_widget(HomeScreen(name="home"))
        for name, title, note in SECTIONS:
            self.sm.add_widget(SectionScreen(title, note, name=name))
        Window.bind(on_keyboard=self.on_key)
        return self.sm

    def go(self, name):
        self.sm.current = name

    def on_key(self, window, key, *args):
        # زر الرجوع في أندرويد
        if key == 27 and self.sm.current != "home":
            self.go("home")
            return True
        return False


if __name__ == "__main__":
    SudanAstroApp().run()
