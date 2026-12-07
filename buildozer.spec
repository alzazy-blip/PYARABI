[app]

# اسم التطبيق وحزمته المحدثة
title = PYArabi
package.name = pyarabi
package.domain = org.alazazi

# مجلد الأكواد والامتدادات الداخلة في المشروع
source.dir = .
source.include_exts = py,ttf,png,jpg,jpeg,atlas,kv

# إصدار التطبيق
version = 0.1

# المكتبات المطلوبة لتشغيل الواجهة واللغة العربية
requirements = python3,kivy==2.2.1,arabic-reshaper,python-bidi

# إعدادات الشاشة والأندرويد ونوع الملف الناتج (APK)
orientation = portrait
fullscreen = 0
android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a
android.allow_backup = True
android.release_artifact = apk

[buildozer]

# مستوى السجل والسماح بالبناء السحابي
log_level = 2
warn_on_root = 0
