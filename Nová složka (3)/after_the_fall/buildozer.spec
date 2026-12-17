[app]
title = After The Fall
package.name = afterthefall
package.domain = com.cart3r.games
source.dir = .
source.include_exts = py,png,jpg,kv,json,atlas,md
version = 0.1.0
requirements = python3,kivy
orientation = landscape
fullscreen = 1
android.permissions = INTERNET
android.api =  target
android.minapi = 23
android.archs = arm64-v8a
# Add original icon assets before release.
# For release signing, configure keystore details outside source control.

[buildozer]
log_level = 2
warn_on_root = 1
