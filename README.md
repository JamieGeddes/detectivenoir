# Detective Quill: Mysteries of New Albery

**[Play it in your browser](https://jamiegeddes.github.io/detectivenoir/)**

[![Title screen: the Meridian Theatre on a rainy night](docs/screenshots/title.jpg)](https://jamiegeddes.github.io/detectivenoir/)

Three family-friendly detective noir mysteries in first person, built with Godot 4.7 and Blender 5.2.

New Albery, 1940s. You are Detective Quill. Pick a mystery under New case; they can be played in any order.

- **The Midnight Star:** a famous sapphire vanishes from the Meridian Theatre during a one-minute blackout.
- **The Clockwork Nightingale:** a night train is stuck in the snow, and a priceless mechanical bird is missing from its case.
- **The Phantom of Gull Rock:** a lighthouse goes dark, a ghostly bell tolls in the fog, and a golden ship's bell is gone.

In each, explore five locations, question four suspects, solve six puzzles and name the culprit.

## Screenshots

| | |
|---|---|
| ![The theatre entrance on Mercury Street in the rain](docs/screenshots/street.jpg) | ![Rows of red seats facing the stage](docs/screenshots/theatre.jpg) |
| Mercury Street | The Meridian Theatre |
| ![A desk by a window in a dark, book-lined office](docs/screenshots/office.jpg) | ![The office in black and white with clues glowing gold](docs/screenshots/detectives_eye.jpg) |
| Quill's office | The Detective's Eye |
| ![The Great Zoltan, with a choice of questions to ask](docs/screenshots/interview.jpg) | ![A grid of wire tiles between a battery and a bulb](docs/screenshots/puzzle.jpg) |
| Questioning a suspect | Mending the fuse box |
| ![A lamplit dining car with snow outside the windows](docs/screenshots/dining.jpg) | ![A steam engine standing in deep snow at night](docs/screenshots/engine.jpg) |
| The dining car | The Northern Comet, going nowhere |
| ![A red and white lighthouse and a cottage above a jetty at night](docs/screenshots/gull_rock.jpg) | ![A lighthouse keeper beside a great glowing glass lens](docs/screenshots/lamp_room.jpg) |
| Gull Rock | The lamp room |

Taken from the desktop version; lighting differs slightly in the browser.

## Play

In a browser: **https://jamiegeddes.github.io/detectivenoir/** (a computer with a keyboard and mouse; about 170 MB to download).

On the desktop, with Godot installed:

    godot --path .

| Action | Keyboard and mouse | Gamepad |
|---|---|---|
| Move / look | WASD or arrows / mouse | Sticks |
| Use, talk | E or left click | A |
| Detective's Eye (clues glow gold) | Q or right click | X |
| Torch | F | Y |
| Notebook | Tab | Back |
| Hint | H | D-pad up |
| Run | Shift | Left stick click |

The browser version has no gamepad support. Its saves stay in that browser.

The game saves as you play and keeps up to six cases. Switch between them, or delete one, under Case files on the title screen.

Settings include black and white film mode, larger text, camera sway and three graphics levels.

## Layout

| Path | Contents |
|---|---|
| `scripts/cases/midnight_star.gd`, `nightingale.gd`, `gull_rock.gd` | Every line of dialogue, clue, goal, hint and accusation (spoilers!) |
| `scripts/story.gd` | Switches between the mysteries |
| `scripts/levels.gd`, `scripts/cases/train_levels.gd`, `island_levels.gd` | Lighting, exits and interactive objects per location |
| `scripts/level.gd` | Turns a Blender file plus that data into a playable place |
| `scripts/puzzles/` | One file per puzzle |
| `tools/blender/` | Python scripts that model everything |
| `scripts/atmosphere.gd` | Fog, light beams and wet reflections for the browser version |
| `tools/web/` | Browser build script, settings and loading page |
| `tests/` | Logic tests, reachability tests and a bot that plays every case |

## Rebuild assets

    tools/build_models.sh [name ...]                 # Blender models
    uv run --with pillow --with numpy tools/make_decals.py
    uv run --with numpy --with soundfile tools/audio/make_audio.py
    uv run --with numpy --with soundfile tools/audio/make_train_audio.py
    uv run --with numpy --with soundfile tools/audio/make_island_audio.py
    python3 tools/fetch_textures.py                  # CC0 surface scans
    uv run --with fonttools tools/make_symbols.py    # Arrows and markers the text fonts lack

## Browser version

    tools/web/build.sh                               # needs Godot's web export templates
    python3 -m http.server -d build/web 8000         # then open http://localhost:8000

Every push to `main` is built and published by `.github/workflows/pages.yml`. Pull requests are built but not published.

`tools/web/build.sh --tests` makes `build/web_tests`, with a page for each part of the test suite (such as `play.html`). Results appear in the browser console.

## Test

    tools/test.sh                                    # about 20 seconds
    tools/shots.sh OUT_DIR office:-1.6,-1.9,1.62:-28:-10

Object names from Blender drive behaviour: `S_` solid, `B_` box collider, `C_` invisible collider, `N_` decoration, `P_` interactive, `H_` hidden until revealed.

## Licences

All models, printed items, sounds and music were made for this game. Third-party material:

| Item | Licence |
|---|---|
| Surface textures, [Poly Haven](https://polyhaven.com) | CC0 |
| Limelight | SIL OFL 1.1 |
| Josefin Sans, and Quill Sans (a renamed fixed-weight copy of it) | SIL OFL 1.1 |
| Special Elite | Apache-2.0 |
| [Godot Engine](https://godotengine.org/license), included in the browser version | MIT |
