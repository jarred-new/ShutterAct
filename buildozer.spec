
[app]

title = ShutterAct

package.name = shuttercount

package.domain = com.jarredapps

source.dir = .

source.include_exts = py,kv,json,png,jpg,jpeg,atlas

version = 1.0

requirements = python3,kivy,requests,plyer,exifread

orientation = portrait

fullscreen = 0

android.api = 35
android.minapi = 24
android.archs = arm64-v8a

android.accept_sdk_license = True
android.skip_update = True

android.entrypoint = org.kivy.android.PythonActivity

android.permissions = INTERNET

# Python-for-Android configuration
p4a.bootstrap = sdl2
p4a.branch = develop

[buildozer]

log_level = 2

warn_on_root = 0