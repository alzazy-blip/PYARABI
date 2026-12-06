# main.py - واجهة تطبيق PYعربي للأندرويد

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
import arabic_reshaper
from bidi.algorithm import get_display
import io
import sys

from engine import محلل_PYعربي, منفذ_PYعربي

def ضبط_العربي(نص):
    نص_متصل = arabic_reshaper.reshape(str(نص))
    return get_display(نص_متصل)

class تطبيق_PYعربي(App):
    def build(self):
        التخطيط = BoxLayout(orientation='vertical', padding=12, spacing=10)

        self.محرر_الكود = TextInput(
            text='كائن البطل\n    الصحة = 100\nنهاية\nاطبع البطل.الصحة',
            font_name='NotoSansArabic.ttf',
            font_size=20,
            halign='right',
            size_hint=(1, 0.5)
        )

        زر_تشغيل = Button(
            text=ضبط_العربي('تشغيل الكود ▶'),
            font_name='NotoSansArabic.ttf',
            font_size=22,
            size_hint=(1, 0.15),
            background_color=(0.1, 0.6, 0.2, 1)
        )
        زر_تشغيل.bind(on_press=self.تشغيل_البرنامج)

        self.شاشة_النتيجة = Label(
            text=ضبط_العربي('النتيجة ستظهر هنا...'),
            font_name='NotoSansArabic.ttf',
            font_size=18,
            halign='right',
            size_hint=(1, 0.35)
        )

        التخطيط.add_widget(self.محرر_الكود)
        التخطيط.add_widget(زر_تشغيل)
        التخطيط.add_widget(self.شاشة_النتيجة)
        return التخطيط

    def تشغيل_البرنامج(self, instance):
        الكود = self.محرر_الكود.text
        مخرجات_قديمة = sys.stdout
        sys.stdout = التقاط = io.StringIO()

        try:
            الرموز = محلل_PYعربي(الكود)
            المفسر = منفذ_PYعربي(الرموز)
            المفسر.شغّل()
            النتيجة = التقاط.getvalue()
        except Exception as خطأ:
            النتيجة = f"خطأ:\n{str(خطأ)}"
        finally:
            sys.stdout = مخرجات_قديمة

        النتيجة_النهائية = النتيجة if النتيجة else "تم التنفيذ بنجاح."
        self.شاشة_النتيجة.text = ضبط_العربي(النتيجة_النهائية)

if __name__ == '__main__':
    تطبيق_PYعربي().run()
