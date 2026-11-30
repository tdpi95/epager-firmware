"""Render the simulator screens shown in README.md (English) and README.vi.md (Vietnamese).

Each language gets the same four screens per board (clock with weather, a notification card, the Digital and
Big faces) with the board's UI language and the notification text in that language:
docs/images/screens/<lang>/<board>-<screen>.png, drawn at 2x (nearest neighbour) so they stay sharp on HiDPI
screens. Rerun after a UI change:

    tools/.venv/bin/python tools/readme_screens.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from fake_board import loopback, png, sample_icons, scenes, scenes_lcd  # noqa: E402
from fake_board.board import FakeBoard  # noqa: E402

OUT = ROOT / "docs" / "images" / "screens"
SCALE = 2
LOCAL_1557 = scenes.TS + 2 * 3600 + 27 * 60  # 15:57 at UTC+7

LANGS: dict[str, dict[str, object]] = {
    "en": {"language": 0, "place": "Ho Chi Minh City", "title": "New message from Minh",
           "body": "Hi! Pho tonight? I booked a table for 7 at Pho Thin. Don't forget your umbrella."},
    "vi": {"language": 1, "place": "TP. Hồ Chí Minh", "title": scenes.VI_TITLE, "body": scenes.VI_BODY},
}


def paper_screens(lang: dict[str, object]) -> dict[str, bytes]:
    def clock_board() -> FakeBoard:
        b = scenes.board()
        loopback.time_sync(b, LOCAL_1557, 420)
        b.set_climate(23.73, 62.97)
        b.set_weather(31.2, 1, True, 32.1, 24.6, 86, str(lang["place"]))
        b.set_wifi_state("connected")
        b.set_battery(80)
        scenes.set_config(b, {"ui.language": lang["language"]})
        return b

    out: dict[str, bytes] = {}
    b = clock_board()
    out["clock"] = b.panel()
    scenes.select_face(b, "epager.digital")
    out["face-digital"] = b.panel()
    scenes.select_face(b, "epager.big")
    out["face-big"] = b.panel()

    b = scenes.board()
    scenes.set_config(b, {"ui.language": lang["language"]})
    b.set_utc(scenes.TS)
    loopback.install_app_icon(b, "com.zing.zalo", sample_icons.zalo())
    scenes.post(b, 1, str(lang["title"]), str(lang["body"]))
    scenes.settle(b)
    out["card"] = b.panel()
    return out


def lcd_screens(lang: dict[str, object]) -> dict[str, bytes]:
    out: dict[str, bytes] = {}
    b = scenes_lcd.board()
    loopback.time_sync(b, LOCAL_1557, 420)
    b.set_weather(31.2, 1, True, 32.1, 24.6, 86, str(lang["place"]))
    b.set_wifi_state("connected")
    b.set_battery(80)
    loopback.config_set(b, {"ui.language": lang["language"]})
    scenes_lcd.settle(b)
    out["clock"] = scenes_lcd.rgb(b)
    scenes_lcd.select_face(b, "epager.digital")
    out["face-digital"] = scenes_lcd.rgb(b)
    scenes_lcd.select_face(b, "epager.big")
    out["face-big"] = scenes_lcd.rgb(b)

    b = scenes_lcd.board()
    loopback.config_set(b, {"ui.language": lang["language"]})
    b.set_utc(scenes.TS)
    loopback.install_app_icon_colour(b, "com.zing.zalo", sample_icons.zalo_colour())
    scenes.post(b, 1, str(lang["title"]), str(lang["body"]))
    scenes_lcd.settle(b)
    scenes_lcd.tap(b, 148, 150)  # expand the body
    out["card"] = scenes_lcd.rgb(b)
    return out


def main() -> int:
    for code, lang in LANGS.items():
        d = OUT / code
        d.mkdir(parents=True, exist_ok=True)
        for name, px in paper_screens(lang).items():
            png.write(d / f"paper-{name}.png", px, 200, 200, SCALE, 1)
        for name, px in lcd_screens(lang).items():
            png.write(d / f"lcd-{name}.png", px, scenes_lcd.WIDTH, scenes_lcd.HEIGHT, SCALE, 3)
        print(f"wrote {d.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
