# -*- coding: utf-8 -*-
import csv
import os

from kivy.app import App
from kivy.clock import Clock
from kivy.core.clipboard import Clipboard
from kivy.core.text import LabelBase
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle

import arabic_reshaper
from bidi.algorithm import get_display

FONT_NAME = "Vazirmatn"
FONT_DIR = os.path.join(os.path.dirname(__file__), "assets")
LabelBase.register(
    name=FONT_NAME,
    fn_regular=os.path.join(FONT_DIR, "Vazirmatn-Regular.ttf"),
    fn_bold=os.path.join(FONT_DIR, "Vazirmatn-Bold.ttf"),
)


def fa(text):
    """Shape and reorder Persian/Arabic text for display in Kivy labels."""
    return get_display(arabic_reshaper.reshape(str(text)))


class Panel(BoxLayout):
    def __init__(self, bg=(0.08, 0.13, 0.18, 1), radius=14, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*bg)
            self.rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(radius)])
        self.bind(pos=self._update_rect, size=self._update_rect)

    def _update_rect(self, *_):
        self.rect.pos = self.pos
        self.rect.size = self.size


class GearApp(App):
    title = "Bazelan Gear Calculator"

    def build(self):
        self.results = []
        root = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(10))
        with root.canvas.before:
            Color(0.055, 0.085, 0.12, 1)
            self.bg_rect = RoundedRectangle(pos=root.pos, size=root.size)
        root.bind(pos=self._bg_update, size=self._bg_update)

        header = Panel(orientation="vertical", size_hint_y=None, height=dp(82),
                       padding=[dp(15), dp(10)], spacing=dp(3), bg=(0.09, 0.16, 0.23, 1))
        header.add_widget(Label(text="BAZELAN", bold=True, font_size="23sp",
                                font_name=FONT_NAME, color=(0.96, 0.78, 0.40, 1), halign="right"))
        header.add_widget(Label(text=fa("محاسبه‌گر چرخ‌دنده و تقسیمات"), font_size="15sp",
                                font_name=FONT_NAME, color=(0.88, 0.92, 0.96, 1), halign="right"))
        root.add_widget(header)

        form = Panel(orientation="vertical", size_hint_y=None, height=dp(330),
                     padding=dp(12), spacing=dp(7), bg=(0.085, 0.13, 0.18, 1))
        self.nahaii = self.add_field(form, "تعداد تقسیمات نهایی", "180")
        self.nakh = self.add_field(form, "تعداد نخ", "1")
        self.brass = self.add_field(form, "دنده‌های برنجی سر شفت", "40, 50, 56, 70")
        self.gearbox = self.add_field(form, "دنده‌های موجود گیربکس", "45, 30, 35, 50, 39, 36, 50, 33, 60")
        range_row = BoxLayout(size_hint_y=None, height=dp(58), spacing=dp(8))
        self.range_start = self.add_labeled_input(range_row, "از دنده", "10")
        self.range_end = self.add_labeled_input(range_row, "تا دنده", "100")
        form.add_widget(range_row)
        root.add_widget(form)

        formula = Label(
            text=fa("فرمول: دنده اصلی × تقسیمات = دنده برنجی × نخ × دنده واسطه"),
            size_hint_y=None, height=dp(42), font_size="12sp",
            font_name=FONT_NAME, color=(0.96, 0.78, 0.40, 1), halign="center", valign="middle"
        )
        formula.bind(size=lambda w, s: setattr(w, "text_size", s))
        root.add_widget(formula)

        actions = GridLayout(cols=2, size_hint_y=None, height=dp(94), spacing=dp(8))
        calc = self.make_button("محاسبه ترکیب‌ها", (0.82, 0.59, 0.20, 1), (0.08, 0.11, 0.14, 1))
        calc.bind(on_release=self.calculate)
        copy = self.make_button("کپی نتایج")
        copy.bind(on_release=self.copy_results)
        save = self.make_button("ذخیره CSV")
        save.bind(on_release=self.save_csv)
        clear = self.make_button("پاک کردن")
        clear.bind(on_release=self.clear_results)
        for b in (calc, copy, save, clear):
            actions.add_widget(b)
        root.add_widget(actions)

        self.summary = Label(text=fa("هنوز محاسبه‌ای انجام نشده"), size_hint_y=None,
                             height=dp(32), font_name=FONT_NAME,
                             color=(0.96, 0.78, 0.40, 1), font_size="13sp")
        root.add_widget(self.summary)

        self.result_box = GridLayout(cols=1, spacing=dp(6), size_hint_y=None, padding=[0, dp(2)])
        self.result_box.bind(minimum_height=self.result_box.setter("height"))
        scroll = ScrollView(do_scroll_x=False, bar_width=dp(5))
        scroll.add_widget(self.result_box)
        root.add_widget(scroll)

        footer = Label(text=fa("ابتدا دنده‌های موجود بررسی می‌شوند؛ در صورت نبود جواب، بازه انتخابی شما بررسی خواهد شد."),
                       size_hint_y=None, height=dp(40), font_size="10sp", font_name=FONT_NAME,
                       color=(0.60, 0.68, 0.75, 1), halign="center", valign="middle")
        footer.bind(size=lambda w, s: setattr(w, "text_size", s))
        root.add_widget(footer)
        return root

    def _bg_update(self, widget, *_):
        self.bg_rect.pos = widget.pos
        self.bg_rect.size = widget.size

    def add_field(self, parent, label, value):
        row = BoxLayout(size_hint_y=None, height=dp(56), spacing=dp(8))
        field = self.add_labeled_input(row, label, value)
        parent.add_widget(row)
        return field

    def add_labeled_input(self, parent, label, value):
        box = BoxLayout(orientation="vertical", spacing=dp(2))
        box.add_widget(Label(text=fa(label), size_hint_y=0.42, font_size="11sp",
                             font_name=FONT_NAME, color=(0.75, 0.82, 0.88, 1), halign="right"))
        field = TextInput(text=value, multiline=False, input_filter="int" if label in
                          ("تعداد تقسیمات نهایی", "تعداد نخ", "از دنده", "تا دنده") else None,
                          halign="center", font_size="14sp", font_name=FONT_NAME, size_hint_y=0.58,
                          background_normal="", background_active="",
                          background_color=(0.045, 0.075, 0.105, 1),
                          foreground_color=(0.95, 0.97, 0.99, 1),
                          cursor_color=(0.96, 0.78, 0.40, 1), padding=[dp(7), dp(7)])
        box.add_widget(field)
        parent.add_widget(box)
        return field

    def make_button(self, text, bg=(0.15, 0.24, 0.32, 1), fg=(0.93, 0.96, 0.98, 1)):
        return Button(text=fa(text), font_size="12sp", font_name=FONT_NAME, bold=True,
                      background_normal="", background_down="",
                      background_color=bg, color=fg)

    @staticmethod
    def parse_list(value, title):
        try:
            values = [int(x.strip()) for x in value.replace("،", ",").split(",") if x.strip()]
        except ValueError:
            raise ValueError(f"{title}: فقط عدد صحیح وارد کنید.")
        if not values or any(x <= 0 for x in values):
            raise ValueError(f"{title}: فهرست باید شامل اعداد مثبت باشد.")
        return list(dict.fromkeys(values))

    def calculate(self, *_):
        try:
            nahaii = int(self.nahaii.text)
            nakh = int(self.nakh.text)
            start = int(self.range_start.text)
            end = int(self.range_end.text)
            if min(nahaii, nakh, start, end) <= 0 or start > end:
                raise ValueError("مقادیر باید مثبت باشند و شروع بازه از پایان آن بیشتر نباشد.")
            brass = self.parse_list(self.brass.text, "دنده‌های برنجی")
            gearbox = self.parse_list(self.gearbox.text, "دنده‌های گیربکس")
        except Exception as e:
            self.show_message(str(e))
            return

        self.results = self.search(gearbox, brass, nahaii, nakh, "دنده‌های موجود")
        stage = "دنده‌های موجود"
        if not self.results:
            gear_range = list(range(start, end + 1))
            self.results = self.search(gear_range, brass, nahaii, nakh, f"بازه {start} تا {end}")
            stage = f"بازه {start} تا {end}"

        self.result_box.clear_widgets()
        if self.results:
            self.summary.text = fa(f"تعداد جواب‌ها: {len(self.results)}  |  جست‌وجو: {stage}")
            for i, r in enumerate(self.results, 1):
                line = (f"{i:03d}   |   اصلی: {r[0]}   |   واسطه: {r[1]}   |   برنجی: {r[2]}")
                card = Panel(size_hint_y=None, height=dp(48), padding=[dp(8), dp(4)],
                             bg=(0.12, 0.20, 0.27, 1))
                card.add_widget(Label(text=fa(line), font_size="12sp", font_name=FONT_NAME,
                                      color=(0.94, 0.96, 0.98, 1), halign="center"))
                self.result_box.add_widget(card)
        else:
            self.summary.text = fa("هیچ ترکیب معتبری پیدا نشد.")
            self.show_message("با دنده‌های موجود و بازه انتخابی، جوابی پیدا نشد.")

    @staticmethod
    def search(gears, brass, nahaii, nakh, stage):
        out = []
        # حفظ ترتیب ورودی و حذف تکرارهای عددی
        for main in gears:
            for intermediate in gears:
                for b in brass:
                    left = main * nahaii
                    right = b * nakh * intermediate
                    if left == right:
                        out.append((main, intermediate, b, stage, left, right))
        return out

    def copy_results(self, *_):
        if not self.results:
            self.show_message("ابتدا محاسبه را انجام دهید.")
            return
        lines = ["ردیف\tدنده اصلی\tدنده واسطه\tدنده برنجی\tمرحله"]
        for i, r in enumerate(self.results, 1):
            lines.append(f"{i}\t{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}")
        Clipboard.copy("\n".join(lines))
        self.summary.text = fa("نتایج کپی شدند.")

    def save_csv(self, *_):
        if not self.results:
            self.show_message("نتیجه‌ای برای ذخیره وجود ندارد.")
            return
        path = os.path.join(self.user_data_dir, "bazelan_gear_results.csv")
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(["ردیف", "دنده اصلی", "دنده واسطه", "دنده برنجی", "مرحله", "سمت چپ", "سمت راست"])
            for i, r in enumerate(self.results, 1):
                writer.writerow([i, r[0], r[1], r[2], r[3], r[4], r[5]])
        self.show_message("فایل CSV ذخیره شد:\n" + path)

    def clear_results(self, *_):
        self.results = []
        self.result_box.clear_widgets()
        self.summary.text = fa("نتایج پاک شدند.")

    def show_message(self, message):
        # A compact in-app message avoids platform-specific dialog issues.
        self.summary.text = fa(message)
        Clock.schedule_once(lambda dt: None, 0)


if __name__ == "__main__":
    GearApp().run()
