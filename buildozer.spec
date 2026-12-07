[app]
title = Sudan Astro and Space
package.name = sudanastrospace
package.domain = org.elnzer
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,json
source.exclude_dirs = .github,bin,.git
version = 0.1
requirements = python3,kivy==2.3.0,arabic-reshaper,python-bidi==0.4.2,six,requests,certifi,urllib3,idna,charset-normalizer
orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
