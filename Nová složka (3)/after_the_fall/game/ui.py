from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.metrics import dp
from kivy.graphics import Color, RoundedRectangle
from .state import Player
from .world import CITY, scavenge, travel_index
from .systems import resolve_encounter, ZOMBIE_TYPES, DIALOGUE

BG = (0.035, 0.035, 0.045, 1)
RED = (0.72, 0.10, 0.13, 1)
WHITE = (0.92, 0.92, 0.92, 1)

class GameScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=dp(12), spacing=dp(8), **kwargs)
        self.player = Player()
        self.quality = "MEDIUM"
        self.message = "The city is quiet. Find supplies before nightfall."
        self.dialogue_step = {}
        with self.canvas.before:
            Color(*BG)
            self.bg = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(12)])
        self.bind(pos=self._update_bg, size=self._update_bg)
        self.build_ui()
        self.refresh()

    def _update_bg(self, *_):
        self.bg.pos, self.bg.size = self.pos, self.size

    def build_ui(self):
        header = BoxLayout(size_hint_y=None, height=dp(42))
        header.add_widget(Label(text="[b]AFTER THE FALL[/b]", markup=True, color=(1,.25,.28,1),
                                font_size="22sp", halign="left"))
        header.add_widget(self.make_button("SETTINGS", self.settings, width=dp(110)))
        self.add_widget(header)

        self.stats = Label(text="", markup=True, size_hint_y=None, height=dp(52),
                           color=WHITE, halign="left", valign="middle")
        self.stats.bind(size=lambda w, s: setattr(w, "text_size", s))
        self.add_widget(self.stats)

        self.location_label = Label(text="", markup=True, color=WHITE, size_hint_y=None,
                                    height=dp(70), halign="left", valign="middle")
        self.location_label.bind(size=lambda w, s: setattr(w, "text_size", s))
        self.add_widget(self.location_label)

        self.log = Label(text="", color=(.88,.82,.82,1), halign="left", valign="top")
        self.log.bind(size=lambda w, s: setattr(w, "text_size", s))
        self.add_widget(self.log)

        grid = GridLayout(cols=2, spacing=dp(8), size_hint_y=None)
        grid.bind(minimum_height=grid.setter("height"))
        actions = [
            ("SCAVENGE", self.do_scavenge), ("TRAVEL", self.travel),
            ("EAT FOOD", lambda *_: self.consume("food")),
            ("DRINK WATER", lambda *_: self.consume("water")),
            ("BUILD SHELTER", self.build_shelter), ("TALK", self.talk),
            ("ENCOUNTER", self.encounter), ("NEXT DAY", self.next_day),
        ]
        for label, callback in actions:
            grid.add_widget(self.make_button(label, callback, height=dp(48)))
        self.add_widget(grid)

        self.add_widget(Label(text="Single-player offline prototype • Multiplayer server scaffold included",
                              color=(.55,.55,.58,1), font_size="10sp", size_hint_y=None, height=dp(22)))

    def make_button(self, text, callback, width=None, height=dp(46)):
        btn = Button(text=text, size_hint_y=None, height=height,
                     size_hint_x=None if width else 1, width=width or 0,
                     background_normal="", background_color=RED,
                     color=WHITE, font_size="13sp")
        btn.bind(on_release=callback)
        return btn

    def popup(self, title, body):
        content = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(10))
        label = Label(text=body, color=WHITE, halign="left", valign="middle")
        label.bind(size=lambda w, s: setattr(w, "text_size", s))
        content.add_widget(label)
        close = self.make_button("CLOSE", lambda *_: pop.dismiss())
        content.add_widget(close)
        pop = Popup(title=title, content=content, size_hint=(.88,.65),
                    title_color=(1,.3,.3,1), separator_color=RED)
        pop.open()

    def refresh(self):
        p = self.player
        loc = CITY[p.location_index]
        inv = "  ".join(f"{k.title()}: {v}" for k,v in p.inventory.items())
        self.stats.text = (f"[b]HP {p.health}[/b]   Hunger {p.hunger}   Thirst {p.thirst}   Day {p.day}\\n"
                           f"Shelter Lv.{p.shelter_level}   {inv}")
        self.location_label.text = f"[b]{loc.name}[/b]\\n{loc.description}"
        self.log.text = self.message
        if not p.alive:
            self.popup("RUN ENDED", "Your survivor has fallen. Close the message and restart the app for a fresh prototype run.")

    def do_scavenge(self, *_):
        loc = CITY[self.player.location_index]
        item, amount = scavenge(loc)
        self.player.add_item(item, amount)
        self.player.advance_time()
        self.message = f"You searched {loc.name} and found {amount} {item}."
        self.refresh()

    def travel(self, *_):
        self.player.location_index = travel_index(self.player.location_index)
        self.player.advance_time()
        self.message = f"You reached {CITY[self.player.location_index].name}. Keep an eye out for survivors."
        self.refresh()

    def consume(self, item):
        ok = self.player.consume(item)
        self.message = f"You used {item}." if ok else f"No {item} available."
        self.refresh()

    def build_shelter(self, *_):
        ok = self.player.build_shelter()
        self.message = "Shelter upgraded. It offers a small safety bonus." if ok else "Need 4 wood and 3 scrap to upgrade your shelter."
        self.refresh()

    def talk(self, *_):
        survivor = CITY[self.player.location_index].survivor
        if not survivor:
            self.popup("NO ONE HERE", "This location appears deserted. Try exploring another building.")
            return
        lines = DIALOGUE[survivor]
        idx = self.dialogue_step.get(survivor, 0)
        speaker, line = lines[idx]
        self.dialogue_step[survivor] = (idx + 1) % len(lines)
        self.popup(speaker, line)

    def encounter(self, *_):
        import random
        zombie = random.choice(list(ZOMBIE_TYPES))
        self.message = resolve_encounter(self.player, zombie)
        self.player.advance_time()
        self.refresh()

    def next_day(self, *_):
        self.player.advance_time()
        self.message = "A new day begins. Your needs have changed."
        self.refresh()

    def settings(self, *_):
        content = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))
        for quality in ["LOW", "MEDIUM", "HIGH", "ULTRA"]:
            content.add_widget(self.make_button(quality, lambda _b, q=quality: self.set_quality(q)))
        pop = Popup(title="GRAPHICS QUALITY", content=content, size_hint=(.8,.65),
                    title_color=(1,.3,.3,1), separator_color=RED)
        content.add_widget(self.make_button("CLOSE", lambda *_: pop.dismiss()))
        pop.open()

    def set_quality(self, quality):
        self.quality = quality
        self.message = f"Graphics preset set to {quality}. This prototype uses scalable UI; advanced 3D rendering is a future milestone."
        self.refresh()
