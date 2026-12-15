[app]
title = Bazelan Gear Calculator
package.name = bazelangear
package.domain = com.bazelan
source.dir = .
source.include_exts = py,kv,png,jpg,ttf,otf,csv
version = 1.0.0
requirements = python3,kivy==2.3.1,arabic-reshaper,python-bidi
orientation = portrait
fullscreen = 0
android.permissions =
android.api = 35
android.build_tools_version = 36.0.0
android.minapi = 23
android.ndk = 28c
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.skip_update = False
android.allow_backup = False
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1
