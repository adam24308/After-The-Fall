from kivy.app import App
from kivy.core.window import Window
from kivy.utils import platform
from game.ui import GameScreen

if platform not in ("android", "ios"):
    Window.size = (960, 600)
    Window.clearcolor = (0.035, 0.035, 0.045, 1)

class AfterTheFallApp(App):
    title = "After The Fall"
    def build(self):
        return GameScreen()

if __name__ == "__main__":
    AfterTheFallApp().run()
