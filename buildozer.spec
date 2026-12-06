[app]

# اسم التطبيق الظاهر على الموبايل
title = PYArabi

# اسم الحزمة البرمجية (حروف صغيرة بدون مسافات)
package.name = pyarabi

# نطاق الحزمة
package.domain = org.pyarabi

# مجلد الكود المصدري
source.dir = .

# الامتدادات المسموح بتضمينها داخل التطبيق (تشمل بايثون والخطوط)
source.include_exts = py,png,jpg,kv,atlas,ttf

# رقم الإصدار
version = 0.1

# المكتبات المطلوبة لتشغيل محرك PYعربي والخط العربي المتصل
requirements = python3,kivy,arabic-reshaper,python-bidi

# اتجاه الشاشة (عمودي)
orientation = portrait

# ملء الشاشة (0 = إظهار شريط الإشعارات العلوي)
fullscreen = 0

# صلاحيات الأندرويد (الملفات، الإنترنت، التشغيل التلقائي، والفحص)
android.permissions = INTERNET, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, MANAGE_EXTERNAL_STORAGE, RECEIVE_BOOT_COMPLETED, QUERY_ALL_PACKAGES, REQUEST_INSTALL_PACKAGES

# إعدادات إصدار أندرويد و NDK المستقرة في Colab
android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True

# معماريات المعالجات المدعومة (لتعمل على جميع هواتف الأندرويد الحديثة والقديمة)
android.archs = arm64-v8a, armeabi-v7a

# السماح بالنسخ الاحتياطي
android.allow_backup = True

[buildozer]

# مستوى تفاصيل سجل البناء (2 = عرض كامل التفاصيل)
log_level = 2

# تعطيل تحذير العمل كـ root أثناء البناء في Google Colab
warn_on_root = 0

android.build_tools = 35.0.0
