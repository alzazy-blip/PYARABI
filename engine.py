الكلمات_المفتاحية = {
    "اطبع", "متغير", "لو", "وإلا", "كائن", "نهاية",
    "كرر", "مرات", "طالما", "دالة", "استدع", "قائمة", "اضف", "الى"
}

def محلل_PYعربي(الكود):
    الرموز = []
    مؤشر = 0
    الطول = len(الكود)
    while مؤشر < الطول:
        حرف = الكود[مؤشر]
        if حرف.isspace():
            مؤشر += 1
            continue
        if حرف == "#":
            while مؤشر < الطول and الكود[مؤشر] != "\n":
                مؤشر += 1
            continue
        if "0" <= حرف <= "9":
            رقم = ""
            نقطة_عشرية = False
            while مؤشر < الطول and (("0" <= الكود[مؤشر] <= "9") or (الكود[مؤشر] == "." and not نقطة_عشرية)):
                if الكود[مؤشر] == ".":
                    نقطة_عشرية = True
                رقم += الكود[مؤشر]
                مؤشر += 1
            الرموز.append(("NUMBER", float(رقم) if نقطة_عشرية else int(رقم)))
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
            if كلمة == "إلى": كلمة = "الى"
            elif كلمة == "استدعِ": كلمة = "استدع"
            الرموز.append(("KEYWORD" if كلمة in الكلمات_المفتاحية else "IDENTIFIER", كلمة))
            continue
        if حرف in "()[].,":
            الرموز.append(("SYMBOL", حرف))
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
        raise SyntaxError(f"[PYعربي Syntax Error] رمز غير مدعوم: '{حرف}'")
    return الرموز

class منفذ_PYعربي:
    def __init__(self, الرموز):
        self.الرموز = الرموز
        self.مؤشر = 0
        self.الذاكرة = {}
        self.الدوال = {}

    def الرمز_الحالي(self):
        return self.الرموز[self.مؤشر] if self.مؤشر < len(self.الرموز) else None

    def تقدم(self):
        self.مؤشر += 1

    def تخطى_البلوك_حتى(self, الكلمات_المتوقفة):
        عمق = 0
        while self.الرمز_الحالي() is not None:
            رمز = self.الرمز_الحالي()
            if رمز[0] == "KEYWORD":
                if رمز[1] in ("لو", "كرر", "طالما", "كائن", "دالة"): عمق += 1
                elif رمز[1] == "نهاية":
                    if عمق == 0 and "نهاية" in الكلمات_المتوقفة: return
                    عمق -= 1
                elif رمز[1] in الكلمات_المتوقفة and عمق == 0: return
            self.تقدم()
        raise SyntaxError(f"[PYعربي Syntax Error] متوقع إحدى الكلمات: {الكلمات_المتوقفة}")

    def احسب_القيمة(self):
        رمز = self.الرمز_الحالي()
        if not رمز: raise SyntaxError("[PYعربي Syntax Error] قيمة مفقودة!")
        if رمز[0] in ("NUMBER", "STRING"):
            القيمة = رمز[1]
            self.تقدم()
        elif رمز == ("SYMBOL", "["):
            self.تقدم()
            عناصر = []
            while self.الرمز_الحالي() and self.الرمز_الحالي() != ("SYMBOL", "]"):
                عناصر.append(self.احسب_القيمة())
                if self.الرمز_الحالي() == ("SYMBOL", ","): self.تقدم()
            if self.الرمز_الحالي() != ("SYMBOL", "]"): raise SyntaxError("[PYعربي Syntax Error] نسيت تقفل القائمة بـ ']'")
            self.تقدم()
            القيمة = عناصر
        elif رمز[0] == "IDENTIFIER":
            اسم = رمز[1]
            if اسم not in self.الذاكرة: raise NameError(f"[PYعربي Name Error] '{اسم}' غير معرف!")
            القيمة = self.الذاكرة[اسم]
            self.تقدم()
            while self.الرمز_الحالي() in (("SYMBOL", "."), ("SYMBOL", "[")):
                if self.الرمز_الحالي() == ("SYMBOL", "."):
                    self.تقدم()
                    خاصية = self.الرمز_الحالي()
                    if not خاصية or خاصية[0] != "IDENTIFIER": raise SyntaxError("[PYعربي Syntax Error] متوقع اسم خاصية بعد النقطة")
                    if not isinstance(القيمة, dict) or خاصية[1] not in القيمة: raise NameError(f"[PYعربي Name Error] الخاصية '{خاصية[1]}' غير موجودة!")
                    القيمة = القيمة[خاصية[1]]
                    self.تقدم()
                elif self.الرمز_الحالي() == ("SYMBOL", "["):
                    self.تقدم()
                    فهرس = int(self.احسب_القيمة())
                    if self.الرمز_الحالي() != ("SYMBOL", "]"): raise SyntaxError("[PYعربي Syntax Error] نسيت تقفل القوس ']'")
                    self.تقدم()
                    القيمة = القيمة[فهرس]
        else:
            raise SyntaxError(f"[PYعربي Syntax Error] قيمة غير متوقعة: {رمز[1]}")
        while self.الرمز_الحالي() and self.الرمز_الحالي()[0] == "OPERATOR" and self.الرمز_الحالي()[1] in "+-*/":
            عملية = self.الرمز_الحالي()[1]
            self.تقدم()
            الطرف_الثاني = self.احسب_القيمة()
            if عملية == "+":
                القيمة = (str(القيمة) + str(الطرف_الثاني)) if (isinstance(القيمة, str) or isinstance(الطرف_الثاني, str)) else (القيمة + الطرف_الثاني)
            elif عملية == "-": القيمة -= الطرف_الثاني
            elif عملية == "*": القيمة *= الطرف_الثاني
            elif عملية == "/": القيمة /= الطرف_الثاني
        return القيمة

    def افحص_الشرط(self):
        يسار = self.احسب_القيمة()
        مقارنة = self.الرمز_الحالي()
        if not مقارنة or مقارنة[0] != "COMPARE": raise SyntaxError("[PYعربي Syntax Error] متوقع علامة مقارنة")
        علامة = مقارنة[1]
        self.تقدم()
        يمين = self.احسب_القيمة()
        return {"==": يسار == يمين, "!=": يسار != يمين, ">": يسار > يمين, "<": يسار < يمين, ">=": يسار >= يمين, "<=": يسار <= يمين}[علامة]

    def نفذ_امر_واحد(self):
        رمز = self.الرمز_الحالي()
        if رمز == ("KEYWORD", "كائن"):
            self.تقدم()
            اسم_الكائن = self.الرمز_الحالي()
            if not اسم_الكائن or اسم_الكائن[0] != "IDENTIFIER": raise SyntaxError("[PYعربي Syntax Error] لازم تكتب اسم الكائن")
            self.تقدم()
            خصائص_الكائن = {}
            while self.الرمز_الحالي() and self.الرمز_الحالي() != ("KEYWORD", "نهاية"):
                اسم_الخاصية = self.الرمز_الحالي()
                self.تقدم()
                if self.الرمز_الحالي() != ("OPERATOR", "="): raise SyntaxError("[PYعربي Syntax Error] ناقص علامة '='")
                self.تقدم()
                خصائص_الكائن[اسم_الخاصية[1]] = self.احسب_القيمة()
            if self.الرمز_الحالي() != ("KEYWORD", "نهاية"): raise SyntaxError("[PYعربي Syntax Error] نسيت 'نهاية'")
            self.تقدم()
            self.الذاكرة[اسم_الكائن[1]] = خصائص_الكائن
        elif رمز in (("KEYWORD", "متغير"), ("KEYWORD", "قائمة")):
            self.تقدم()
            اسم = self.الرمز_الحالي()
            self.تقدم()
            if self.الرمز_الحالي() != ("OPERATOR", "="): raise SyntaxError("[PYعربي Syntax Error] ناقص علامة '='")
            self.تقدم()
            self.الذاكرة[اسم[1]] = self.احسب_القيمة()
        elif رمز == ("KEYWORD", "اضف"):
            self.تقدم()
            if self.الرمز_الحالي() == ("KEYWORD", "الى"): self.تقدم()
            اسم_القائمة = self.الرمز_الحالي()
            self.تقدم()
            self.الذاكرة[اسم_القائمة[1]].append(self.احسب_القيمة())
        elif رمز[0] == "IDENTIFIER":
            اسم = رمز[1]
            self.تقدم()
            if self.الرمز_الحالي() == ("SYMBOL", "."):
                self.تقدم()
                خاصية = self.الرمز_الحالي()
                self.تقدم()
                if self.الرمز_الحالي() != ("OPERATOR", "="): raise SyntaxError("[PYعربي Syntax Error] ناقص علامة '='")
                self.تقدم()
                self.الذاكرة[اسم][خاصية[1]] = self.احسب_القيمة()
            elif self.الرمز_الحالي() == ("OPERATOR", "="):
                self.تقدم()
                self.الذاكرة[اسم] = self.احسب_القيمة()
            else: raise SyntaxError(f"[PYعربي Syntax Error] أمر غير مفهوم: '{اسم}'")
        elif رمز == ("KEYWORD", "اطبع"):
            self.تقدم()
            print(self.احسب_القيمة())
        elif رمز == ("KEYWORD", "لو"):
            self.تقدم()
            النتيجة = self.افحص_الشرط()
            if النتيجة:
                while self.الرمز_الحالي() and self.الرمز_الحالي()[1] not in ("وإلا", "نهاية"): self.نفذ_امر_واحد()
                if self.الرمز_الحالي() == ("KEYWORD", "وإلا"):
                    self.تقدم()
                    self.تخطى_البلوك_حتى({"نهاية"})
            else:
                self.تخطى_البلوك_حتى({"وإلا", "نهاية"})
                if self.الرمز_الحالي() == ("KEYWORD", "وإلا"):
                    self.تقدم()
                    while self.الرمز_الحالي() and self.الرمز_الحالي() != ("KEYWORD", "نهاية"): self.نفذ_امر_واحد()
            if self.الرمز_الحالي() != ("KEYWORD", "نهاية"): raise SyntaxError("[PYعربي Syntax Error] نسيت 'نهاية'")
            self.تقدم()
        elif رمز == ("KEYWORD", "كرر"):
            self.تقدم()
            عدد_المرات = int(self.احسب_القيمة())
            if self.الرمز_الحالي() == ("KEYWORD", "مرات"): self.تقدم()
            بداية_الحلقة = self.مؤشر
            for _ in range(عدد_المرات):
                self.مؤشر = بداية_الحلقة
                while self.الرمز_الحالي() and self.الرمز_الحالي() != ("KEYWORD", "نهاية"): self.نفذ_امر_واحد()
            if عدد_المرات == 0: self.تخطى_البلوك_حتى({"نهاية"})
            if self.الرمز_الحالي() != ("KEYWORD", "نهاية"): raise SyntaxError("[PYعربي Syntax Error] نسيت 'نهاية'")
            self.تقدم()
        elif رمز == ("KEYWORD", "طالما"):
            self.تقدم()
            بداية_الشرط = self.مؤشر
