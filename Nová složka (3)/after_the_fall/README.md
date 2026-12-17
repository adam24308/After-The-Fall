# AFTER THE FALL
Android-first zombie survival game starter project.

## Current implementation
- Kivy mobile client with touch-friendly screens.
- Offline survival loop: health, hunger, thirst, scavenging, inventory.
- Shelter construction using gathered resources.
- Procedural city block/location discovery.
- Survivor dialogue and quest-style objectives.
- Abstract, fictional zombie encounters (non-graphic).
- Graphics quality presets and scalable UI.
- Optional FastAPI/WebSocket multiplayer server scaffold.
- Unit tests for core survival and crafting rules.

This is a playable **vertical-slice foundation**, not a finished AAA/4K open-world game.
The included renderer is 2D/2.5D UI-oriented. High-end 3D assets, animation, audio,
large-world streaming, persistence, matchmaking, moderation, and production hosting
are separate production milestones.

## Requirements
- Python 3.11+
- Desktop development: `pip install -r requirements.txt`
- Android packaging: Linux environment recommended, Java JDK, Android SDK/NDK,
  then install Buildozer (`pip install buildozer`) and run `buildozer android debug`.

## Run on desktop
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python main.py
```

## Android build
```bash
pip install buildozer
buildozer android debug
```
The first build downloads Android toolchains and can take a while. Test on a real
device. Edit `buildozer.spec` for package name, icon, permissions, and signing.

## Multiplayer server (development scaffold)
```bash
pip install -r server-requirements.txt
uvicorn server.main:app --host 0.0.0.0 --port 8000
```
Connect a WebSocket client to `/ws/{room_id}/{player_id}`.
This server is a development example. Before public release, add authentication,
TLS, rate limits, authoritative simulation, persistence, anti-cheat controls,
moderation/reporting, reconnect handling, and operational monitoring.

## Controls
- Tap **Scavenge** to search the current location.
- Tap **Travel** to discover another city location.
- Tap **Build shelter** to spend gathered materials.
- Tap **Talk** to speak with a survivor when present.
- Tap **Encounter** to resolve a stylized, abstract zombie encounter.
- Use **Settings** to change quality preset.

## Project structure
```text
after_the_fall/
  main.py
  buildozer.spec
  requirements.txt
  server-requirements.txt
  game/
    __init__.py
    state.py
    world.py
    systems.py
    ui.py
  server/
    __init__.py
    main.py
  tests/
    test_game.py
```

## Production roadmap
1. Replace placeholder scene presentation with a dedicated 3D renderer and licensed/
   original environment, character, animation, and audio assets.
2. Implement streamed city districts, navigation meshes, occlusion, LODs, and
   device-specific memory budgets.
3. Add save slots, migrations, cloud saves, and robust offline recovery.
4. Implement server-authoritative multiplayer, accounts, matchmaking, persistence,
   moderation, and secure deployment.
5. Profile on target Android devices; define low/medium/high/ultra budgets.
6. Run accessibility, privacy, security, compatibility, and load testing.

## Intellectual property
Use original characters, story, dialogue, art, names, and audio. This project uses
survival-horror genre conventions but does not include copyrighted Walking Dead
characters, settings, dialogue, or assets.
