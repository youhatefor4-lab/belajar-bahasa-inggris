[app]
title = English for Intermediate
package.name = englishintermediate
package.domain = org.jamil
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0.0
# Keep p4a's pip-only dependency as a universal Python wheel for Android installs.
requirements = python3,kivy==2.3.1,charset-normalizer==3.3.2
icon.filename = assets/app_icon.png
orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 24
android.ndk = 28c
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.allow_backup = False
android.presplash_color = #14243A

p4a.branch = v2026.05.09

[buildozer]
log_level = 2
