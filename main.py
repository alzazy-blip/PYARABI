# main.py - واجهة تطبيق PYعربي مع محرر عربي متصل (RTL)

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
    # معالجة كل سطر على حدة للحفاظ على ترتيب الأسطر
    الأسطر = str(نص).split('\n')
    أسطر_مضبوطة = [get_display(arabic_reshaper.reshape(سطر)) for سطر in الأسطر]
    return '\n'.join(أسطر_مضبوطة)

class محرر_كود_عربي(TextInput):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.النص_الحقيقي = kwargs.get('text', '')
        self.تحديث_العرض()

    def تحديث_العرض(self):
        # عرض النص مشبكاً ومن اليمين لليسار على الشاشة
        self.text = ضبط_العربي(self.النص_الحقيقي)
        # وضع المؤشر في بداية السطر (اليمين)
        self.cursor = (0, len(self.النص_الحقيقي.split('\n')) - 1)

    def insert_text(self, substring, from_undo=False):
        # إضافة الحرف الجديد للنص الأصلي ثم إعادة رسم الشاشة بالعربي المتصل
        self.النص_الحقيقي += substring
        self.تحديث_العرض()

    def do_backspace(self, from_undo=False, mode='bkspc'):
        # حذف آخر حرف من النص الأصلي ثم إعادة رسم الشاشة
        if self.النص_الحقيقي:
            self.النص_الحقيقي = self.النص_الحقيقي[:-1]
            self.تحديث_العرض()

class تطبيق_PYعربي(App):
    def build(self):
        التخطيط = BoxLayout(orientation='vertical', padding=12, spacing=10)

        كود_البداية = 'كائن البطل\n    الصحة = 100\nنهاية\nاطبع البطل.الصحة'

        self.محرر_الكود = محرر_كود_عربي(
            text=كود_البداية,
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
        # إرسال النص الأصلي السليم (غير المعكوس) إلى محرك اللغة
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
