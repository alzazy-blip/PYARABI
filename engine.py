# engine.py - محرك لغة PYعربي (الإصدار 3.0)

الكلمات_المفتاحية = {"اطبع", "متغير", "لو", "كائن", "نهاية"}

def محلل_PYعربي(الكود):
    الرموز = []
    مؤشر = 0
    الطول = len(الكود)

    while مؤشر < الطول:
        حرف = الكود[مؤشر]

        if حرف.isspace():
            مؤشر += 1
            continue

        # قبول الأرقام الإنجليزية (0-9) فقط
        if "0" <= حرف <= "9":
            رقم = ""
            while مؤشر < الطول and ("0" <= الكود[مؤشر] <= "9"):
                رقم += الكود[مؤشر]
                مؤشر += 1
            الرموز.append(("NUMBER", int(رقم)))
            continue

        if حرف == '"':
            مؤشر += 1
            نص = ""
            while مؤشر < الطول and الكود[مؤشر] != '"':
                نص += الكود[مؤشر]
                مؤشر += 1
            if مؤشر >= الطول:
                raise SyntaxError('[PYعربي Syntax Error] نسيت تقفل علامة التنصيص "')
            مؤشر += 1
            الرموز.append(("STRING", نص))
            continue

        if حرف.isalpha() or حرف == "_":
            كلمة = ""
            while مؤشر < الطول and (الكود[مؤشر].isalnum() or الكود[مؤشر] == "_"):
                كلمة += الكود[مؤشر]
                مؤشر += 1
            if كلمة in الكلمات_المفتاحية:
                الرموز.append(("KEYWORD", كلمة))
            else:
                الرموز.append(("IDENTIFIER", كلمة))
            continue

        if حرف == ".":
            الرموز.append(("DOT", "."))
            مؤشر += 1
            continue

        if الكود[مؤشر:مؤشر+2] in ("==", ">=", "<=", "!="):
            الرموز.append(("COMPARE", الكود[مؤشر:مؤشر+2]))
            مؤشر += 2
            continue

        if حرف in "><":
            الرموز.append(("COMPARE", حرف))
            مؤشر += 1
            continue

        if حرف in "+-*/=":
            الرموز.append(("OPERATOR", حرف))
            مؤشر += 1
            continue

        raise SyntaxError(f"[PYعربي Syntax Error] رمز غير مدعوم أو رقم عربي: '{حرف}'")

    return الرموز


class منفذ_PYعربي:
    def __init__(self, الرموز):
        self.الرموز = الرموز
        self.مؤشر = 0
        self.الذاكرة = {}

    def الرمز_الحالي(self):
        return self.الرموز[self.مؤشر] if self.مؤشر < len(self.الرموز) else None

    def تقدم(self):
        self.مؤشر += 1

    def احسب_القيمة(self):
        رمز = self.الرمز_الحالي()
        if not رمز:
            raise SyntaxError("[PYعربي Syntax Error] قيمة مفقودة!")

        if رمز[0] in ("NUMBER", "STRING"):
            القيمة = رمز[1]
            self.تقدم()
        elif رمز[0] == "IDENTIFIER":
            اسم = رمز[1]
            if اسم not in self.الذاكرة:
                raise NameError(f"[PYعربي Name Error] '{اسم}' غير معرف!")
            القيمة = self.الذاكرة[اسم]
            self.تقدم()

            while self.الرمز_الحالي() == ("DOT", "."):
                self.تقدم()
                خاصية = self.الرمز_الحالي()
                if not خاصية or خاصية[0] != "IDENTIFIER":
                    raise SyntaxError("[PYعربي Syntax Error] متوقع اسم خاصية بعد النقطة '.'")
                if not isinstance(القيمة, dict) or خاصية[1] not in القيمة:
                    raise NameError(f"[PYعربي Name Error] الخاصية '{خاصية[1]}' غير موجودة داخل الكائن!")
                القيمة = القيمة[خاصية[1]]
                self.تقدم()
        else:
            raise SyntaxError(f"[PYعربي Syntax Error] قيمة غير متوقعة: {رمز[1]}")

        while self.الرمز_الحالي() and self.الرمز_الحالي()[0] == "OPERATOR" and self.الرمز_الحالي()[1] in "+-*/":
            عملية = self.الرمز_الحالي()[1]
            self.تقدم()
            الطرف_الثاني = self.احسب_القيمة()
            if عملية == "+": القيمة += الطرف_الثاني
            elif عملية == "-": القيمة -= الطرف_الثاني
            elif عملية == "*": القيمة *= الطرف_الثاني
            elif عملية == "/": القيمة /= الطرف_الثاني

        return القيمة

    def افحص_الشرط(self):
        يسار = self.احسب_القيمة()
        مقارنة = self.الرمز_الحالي()
        if not مقارنة or مقارنة[0] != "COMPARE":
            raise SyntaxError("[PYعربي Syntax Error] متوقع علامة مقارنة (==, >, <) بعد الشرط")
        علامة = مقارنة[1]
        self.تقدم()
        يمين = self.احسب_القيمة()

        if علامة == "==": return يسار == يمين
        if علامة == "!=": return يسار != يمين
        if علامة == ">":  return يسار > يمين
        if علامة == "<":  return يسار < يمين
        if علامة == ">=": return يسار >= يمين
        if علامة == "<=": return يسار <= يمين

    def نفذ_امر_واحد(self):
        رمز = self.الرمز_الحالي()

        if رمز == ("KEYWORD", "كائن"):
            self.تقدم()
            اسم_الكائن = self.الرمز_الحالي()
            if not اسم_الكائن or اسم_الكائن[0] != "IDENTIFIER":
                raise SyntaxError("[PYعربي Syntax Error] لازم تكتب اسم الكائن بعد كلمة 'كائن'")
            self.تقدم()

            خصائص_الكائن = {}
            while self.الرمز_الحالي() and self.الرمز_الحالي() != ("KEYWORD", "نهاية"):
                اسم_الخاصية = self.الرمز_الحالي()
                if not اسم_الخاصية or اسم_الخاصية[0] != "IDENTIFIER":
                    raise SyntaxError("[PYعربي Syntax Error] خطأ في تعريف خاصية داخل الكائن")
                self.تقدم()

                if self.الرمز_الحالي() != ("OPERATOR", "="):
                    raise SyntaxError("[PYعربي Syntax Error] ناقص علامة '=' بعد اسم الخاصية")
                self.تقدم()

                خصائص_الكائن[اسم_الخاصية[1]] = self.احسب_القيمة()

            if self.الرمز_الحالي() == ("KEYWORD", "نهاية"):
                self.تقدم()
            else:
                raise SyntaxError("[PYعربي Syntax Error] نسيت تقفل الكائن بكلمة 'نهاية'")

            self.الذاكرة[اسم_الكائن[1]] = خصائص_الكائن

        elif رمز[0] == "IDENTIFIER":
            اسم_الكائن = رمز[1]
            self.تقدم()
            if self.الرمز_الحالي() != ("DOT", "."):
                raise SyntaxError(f"[PYعربي Syntax Error] أمر غير مفهوم: '{اسم_الكائن}'")
            self.تقدم()
            اسم_الخاصية = self.الرمز_الحالي()
            if not اسم_الخاصية or اسم_الخاصية[0] != "IDENTIFIER":
                raise SyntaxError("[PYعربي Syntax Error] متوقع اسم خاصية بعد النقطة")
            self.تقدم()
            if self.الرمز_الحالي() != ("OPERATOR", "="):
                raise SyntaxError("[PYعربي Syntax Error] ناقص علامة '=' لتعديل الخاصية")
            self.تقدم()

            if اسم_الكائن not in self.الذاكرة or not isinstance(self.الذاكرة[اسم_الكائن], dict):
                raise NameError(f"[PYعربي Name Error] الكائن '{اسم_الكائن}' غير موجود!")

            self.الذاكرة[اسم_الكائن][اسم_الخاصية[1]] = self.احسب_القيمة()

        elif رمز == ("KEYWORD", "متغير"):
            self.تقدم()
            اسم = self.الرمز_الحالي()
            if not اسم or اسم[0] != "IDENTIFIER":
                raise SyntaxError("[PYعربي Syntax Error] لازم تكتب اسم المتغير بعد 'متغير'")
            self.تقدم()
            if self.الرمز_الحالي() != ("OPERATOR", "="):
                raise SyntaxError("[PYعربي Syntax Error] ناقص علامة '='")
            self.تقدم()
            self.الذاكرة[اسم[1]] = self.احسب_القيمة()

        elif رمز == ("KEYWORD", "اطبع"):
            self.تقدم()
            print(self.احسب_القيمة())

        elif رمز == ("KEYWORD", "لو"):
            self.تقدم()
            النتيجة = self.افحص_الشرط()
            if النتيجة:
                while self.الرمز_الحالي() and self.الرمز_الحالي() != ("KEYWORD", "نهاية"):
                    self.نفذ_امر_واحد()
                if self.الرمز_الحالي() == ("KEYWORD", "نهاية"):
                    self.تقدم()
                else:
                    raise SyntaxError("[PYعربي Syntax Error] نسيت تكتب كلمة 'نهاية' لقفل جملة 'لو'")
            else:
                while self.الرمز_الحالي() and self.الرمز_الحالي() != ("KEYWORD", "نهاية"):
                    self.تقدم()
                if self.الرمز_الحالي() == ("KEYWORD", "نهاية"):
                    self.تقدم()
        else:
            raise SyntaxError(f"[PYعربي Syntax Error] أمر غير مفهوم: '{رمز[1]}'")

    def شغّل(self):
        while self.الرمز_الحالي() is not None:
            self.نفذ_امر_واحد()
