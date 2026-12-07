[app]
title = PYArabi
package.name = pyarabi
package.domain = org.alazazi
source.dir = .
source.include_exts = py,ttf,png,jpg,jpeg,atlas,kv
version = 0.1
requirements = python3,kivy==2.2.1,arabic-reshaper,python-bidi
orientation = portrait
fullscreen = 0
android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.ndk = 25b
android.build_tools = 33.0.2
android.accept_sdk_license = True
android.archs = arm64-v8a
android.allow_backup = True
android.release_artifact = apk

[buildozer]
log_level = 2
warn_on_root = 0
