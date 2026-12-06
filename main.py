# main.py - واجهة تطبيق PYعربي الشاملة (الإصدار 4.0)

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
    if not نص:
        return ""
    الأسطر = str(نص).split('\n')
    أسطر_مضبوطة = [get_display(arabic_reshaper.reshape(سطر)) for سطر in الأسطر]
    return '\n'.join(أسطر_مضبوطة)

class محرر_كود_عربي(TextInput):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.النص_الحقيقي = kwargs.get('text', '')
        self.تحديث_العرض()

    def تحديث_العرض(self):
        self.text = ضبط_العربي(self.النص_الحقيقي)
        self.cursor = (0, len(self.النص_الحقيقي.split('\n')) - 1)

    def insert_text(self, substring, from_undo=False):
        self.النص_الحقيقي += substring
        self.تحديث_العرض()

    def do_backspace(self, from_undo=False, mode='bkspc'):
        if self.النص_الحقيقي:
            self.النص_الحقيقي = self.النص_الحقيقي[:-1]
            self.تحديث_العرض()

    def مسح_الكل(self):
        self.النص_الحقيقي = ""
        self.تحديث_العرض()

class تطبيق_PYعربي(App):
    def build(self):
        التخطيط = BoxLayout(orientation='vertical', padding=12, spacing=10)

        كود_البداية = (
            'كائن البطل\n'
            '    الاسم = "عزازي"\n'
            '    الصحة = 100\n'
            'نهاية\n'
            'كرر 2 مرات\n'
            '    اطبع "أهلاً " + البطل.الاسم\n'
            'نهاية'
        )

        self.محرر_الكود = محرر_كود_عربي(
            text=كود_البداية,
            font_name='NotoSansArabic.ttf',
            font_size=20,
            halign='right',
            size_hint=(1, 0.52)
        )

        شريط_الأزرار = BoxLayout(orientation='horizontal', spacing=10, size_hint=(1, 0.13))

        زر_مسح = Button(
            text=ضبط_العربي('مسح الكود 🗑️'),
            font_name='NotoSansArabic.ttf',
            font_size=18,
            size_hint=(0.35, 1),
            background_color=(0.7, 0.2, 0.2, 1)
        )
        زر_مسح.bind(on_press=self.مسح_المحرر)

        زر_تشغيل = Button(
            text=ضبط_العربي('تشغيل الكود ▶'),
            font_name='NotoSansArabic.ttf',
            font_size=22,
            size_hint=(0.65, 1),
            background_color=(0.1, 0.6, 0.2, 1)
        )
        زر_تشغيل.bind(on_press=self.تشغيل_البرنامج)

        شريط_الأزرار.add_widget(زر_مسح)
        شريط_الأزرار.add_widget(زر_تشغيل)

        self.شاشة_النتيجة = Label(
            text=ضبط_العربي('النتيجة ستظهر هنا...'),
            font_name='NotoSansArabic.ttf',
            font_size=18,
            halign='right',
            size_hint=(1, 0.35)
        )

        التخطيط.add_widget(self.محرر_الكود)
        التخطيط.add_widget(شريط_الأزرار)
        التخطيط.add_widget(self.شاشة_النتيجة)
        return التخطيط

    def مسح_المحرر(self, instance):
        self.محرر_الكود.مسح_الكل()
        self.شاشة_النتيجة.text = ضبط_العربي('تم مسح المحرر...')

    def تشغيل_البرنامج(self, instance):
        الكود = self.محرر_الكود.النص_الحقيقي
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
