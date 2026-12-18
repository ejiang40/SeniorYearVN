## Developer tools ############################################################
##
## Everything here only exists when config.developer is True: that is when the
## game is run from the Ren'Py launcher/SDK. Built and distributed copies of
## the game never show any of it.
##
##   F2   Scene Select: jump to the start of any scene in the game
##   F3   Debug overlay: current scene, music and ambience
##   F4   Toggle fast-skip (skips through text and transitions)
##
## Scenes are found automatically: every label written in a .rpy file in this
## project shows up, in story order. To give one a friendly name, add it to
## dev_scene_titles below. Labels starting with "dev_" or "_" are hidden.

define dev_scene_titles = {
    "start": "Prologue: Rain / walking home",
    "titlecard": "Title card",
    "latenight": "Ch.1: 4 AM, Jack's room",
    "sitbackup": "Ch.1: Sitting back up (after the bed choice)",
    "latenight_moegle": "Ch.1: Moegle chat + Netverse call with Emi",
    "snow_demo": "Tech demo: Snow on the walk home",
    "dream_miki": "Dream: \"When you close your eyes\"",
}

# Planned scenes that aren't written yet. They're listed (dimmed slightly, no
# file location) so the outline is visible from Scene Select, but clicking
# them does nothing. When one gets written, delete it from here: its label
# will show up in the list above automatically.
define dev_upcoming_scenes = [
    "Ch.2: First day at the technical school",
    "Ch.2: The art school across the street",
    "Ch.2: Moving into the dorm",
    "Ch.2: Meeting Emi in person",
    "Ch.3: Lucien calls back",
    "Ch.3: Your scent (memory)",
    "Ch.3: Your face (memory)",
    "Ch.4: First snow of senior year",
    "Ch.4: Under the bridge",
    "Ch.5: Pitter, patter",
]

# Engine labels that should never appear in the list.
define dev_hidden_labels = {
    "splashscreen", "main_menu", "after_load", "after_warp",
    "before_main_menu", "quit", "after_load_title",
}

default persistent.dev_skip_splash = False
default persistent.dev_overlay = False

init python:

    # Track the last scene we entered, for the overlay. Kept outside the save
    # data on purpose: it's debug info, not game state.
    dev_current_label = None

    def dev_label_callback(name, abnormal):
        global dev_current_label
        if name in dev_scene_set():
            dev_current_label = name

    config.label_callbacks.append(dev_label_callback)

    def dev_scene_list():
        """All project labels, as (label, file, line), in story order."""
        scenes = []
        for name in renpy.get_all_labels():
            if not isinstance(name, str):
                continue
            if name.startswith("_") or name.startswith("dev_") or "." in name:
                continue
            if name in dev_hidden_labels:
                continue
            try:
                node = renpy.game.script.lookup(name)
            except Exception:
                continue
            fn = node.filename.replace("\\", "/")
            if not fn.startswith("game/") or not fn.endswith(".rpy"):
                continue
            scenes.append((name, fn[len("game/"):], node.linenumber))

        # script.rpy first, then other files alphabetically, then by line.
        scenes.sort(key=lambda s: (s[1] != "script.rpy", s[1], s[2]))
        return scenes

    _dev_scene_cache = None

    def dev_scene_set():
        global _dev_scene_cache
        if _dev_scene_cache is None:
            _dev_scene_cache = set(s[0] for s in dev_scene_list())
        return _dev_scene_cache

    def dev_stop_all_audio():
        for ch in ("music", "sound", "voice", "audio", "ambience", "ring"):
            try:
                renpy.music.stop(channel=ch, fadeout=0)
            except Exception:
                pass

    def dev_playing(channel):
        try:
            f = renpy.music.get_playing(channel=channel)
        except Exception:
            return None
        if not f:
            return None
        # Drop "<loop 20>"-style prefixes and folders for a short readout.
        return f.split(">")[-1].split("/")[-1]


## Scene Select ###############################################################

screen dev_scene_select():
    tag menu

    use game_menu(_("Scene Select"), scroll="viewport"):

        style_prefix "dev"

        vbox:
            spacing 4

            text _("Jump to the start of a scene (starts a fresh run):") style "dev_hint"

            for name, fn, line in dev_scene_list():
                button:
                    action [SetVariable("dev_jump_target", name), Start("dev_jump_to_scene")]
                    hbox:
                        spacing 10
                        text dev_scene_titles.get(name, name) style "dev_scene_name"
                        text "[fn]:[line]" style "dev_scene_loc"

            for title in dev_upcoming_scenes:
                button:
                    action NullAction()
                    hbox:
                        spacing 10
                        text title style "dev_scene_name" color "#ffffffb0"
                        text "planned" style "dev_scene_loc"

            null height 16
            text _("Options") style "dev_hint"

            textbutton _("Skip boot splash"):
                action ToggleField(persistent, "dev_skip_splash")
            textbutton _("Debug overlay (F3)"):
                action ToggleField(persistent, "dev_overlay")
            textbutton _("Instant text"):
                action If(preferences.text_cps == 0,
                    true=Preference("text speed", config.default_text_cps),
                    false=Preference("text speed", 0))
                selected preferences.text_cps == 0
            textbutton _("Mute all audio"):
                action Preference("all mute", "toggle")
            textbutton _("Reload scripts (Shift+R)"):
                action Function(renpy.reload_script)

            null height 16
            text _("F2 scene select · F3 overlay · F4 fast-skip · Shift+D Ren'Py dev menu · Shift+O console") style "dev_hint"


# Scene Select lands here first. Ren'Py restores the main menu's audio when a
# game starts, so stopping audio from the menu itself doesn't stick (the
# main-menu song used to leak into scenes). Clearing every channel here, inside
# the game, does; then each scene's own music guard sets the right track.
default dev_jump_target = None

label dev_jump_to_scene:
    $ dev_stop_all_audio()
    $ renpy.jump(dev_jump_target or "start")


## Always-on hotkeys + overlay ################################################

screen dev_hotkeys():
    if config.developer:
        key "K_F2" action ShowMenu("dev_scene_select")
        key "K_F3" action ToggleField(persistent, "dev_overlay")
        key "K_F4" action Skip(fast=True)

        if persistent.dev_overlay:
            frame:
                style "dev_overlay_frame"
                vbox:
                    spacing 0
                    text "scene: [dev_current_label!q]" style "dev_overlay_text"
                    $ _m = dev_playing("music") or "-"
                    $ _a = dev_playing("ambience") or "-"
                    text "music: [_m!q]" style "dev_overlay_text"
                    text "ambience: [_a!q]" style "dev_overlay_text"
                    text "skip: [config.skipping!q]" style "dev_overlay_text"

init python:
    config.overlay_screens.append("dev_hotkeys")


## Styles #####################################################################

style dev_button is gui_button:
    xfill True
    padding (8, 4)
    background None
    hover_background "#ffffff22"
    selected_background "#ffffff15"

style dev_button_text is gui_button_text:
    size 18

style dev_scene_name is gui_button_text:
    size 18
    hover_color gui.hover_color

style dev_scene_loc is gui_button_text:
    size 13
    color "#888"
    yalign 0.5

style dev_hint is gui_text:
    size 14
    color "#aaa"

style dev_overlay_frame is frame:
    xalign 1.0 yalign 0.0
    padding (8, 6)
    background "#000a"

style dev_overlay_text is default:
    size 12
    color "#7CFC9A"
    font "DejaVuSans.ttf"
