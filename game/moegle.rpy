## MOEGLE 6.0 #################################################################
##
## A fake random-stranger chat client, in the style of the Pesterchum client.
## The chat is written in the script with a custom statement:
##
##   moegle open                  show the client (no chat yet)
##   moegle connect               start chatting with a random stranger
##   moegle time "05:41"          set the in-chat clock
##   moegle stranger "text"       "Stranger is typing..." then the message
##   moegle stranger "text" typing 3.0   same, with a custom typing time
##   moegle me "text"             Jack types it into the box, then sends it
##   moegle system "text"         a grey "-- text --" line
##   moegle disconnect            the stranger leaves
##   moegle disconnect me         Jack leaves
##   moegle newchat               Jack hits NEW CHAT: fresh log, new stranger
##   moegle error "text"          BZZT: static, shake, error popup, chat lost
##   moegle close                 hide the client
##
## Emoticons the font can't draw (like ಠ_ಠ) are swapped for small images,
## see MOEGLE_EMOTES.
##
## Player choices are ordinary `menu:` blocks: while Moegle is open they
## appear as reply suggestions above the text box instead of the normal menu.
## The whole chat log lives in the store, so saving, loading and rollback
## all work mid-conversation.

# Courier New Bold, like Pesterchum. NOTE: Courier New is a Microsoft font;
# its licence doesn't cover bundling it in a distributed game. Fine for
# development/demos; for a public release licence it or swap in a free
# look-alike such as Courier Prime (OFL).
define MOEGLE_FONT = "fonts/CourierNew-Bold.ttf"
define MOEGLE_TYPE_CPS = 22          # Jack's typing speed in the input box
define MOEGLE_PING = "audio/dialogueclick.mp3"

# Handles and colours. Initials work like Pesterchum's [XX] tags.
define MOEGLE_ME = ("insomniacKeys", "IK", "#2161c9")
define MOEGLE_STRANGER = ("Stranger", "ST", "#b0129a")

default moegle_active = False
default moegle_log = []              # (kind, clock, text) tuples
default moegle_clock = "05:41"
default moegle_typing = False        # stranger typing indicator
default moegle_draft = ""            # text being typed into the input box
default moegle_sending = False       # ==> button flash
default moegle_waiting = False       # click-to-continue marker
default moegle_connected = False
default moegle_mood = "sleepy"
default moegle_newchat_flash = False
default moegle_bzzt = False
default moegle_recent = [
    ("Stranger", "disconnected"),
    ("Stranger", "disconnected"),
    ("Stranger", "you disconnected"),
]

## Parsed before the rest of the script, so `moegle ...` lines are understood.
python early:

    import re as _moegle_re

    ## Custom statement: `moegle <command> ["text"] [typing <seconds>]` ########

    MOEGLE_COMMANDS = ("open", "close", "connect", "disconnect", "newchat", "error", "stranger", "me", "system", "time")

    def _moegle_parse(l):
        cmd = l.word()
        rv = {"cmd": cmd, "text": None, "typing": None, "who": "stranger"}
        if cmd in ("stranger", "me", "system", "time", "error"):
            rv["text"] = l.string()
            if rv["text"] is None:
                l.error("moegle %s needs a quoted string" % cmd)
            if cmd == "stranger" and l.keyword("typing"):
                rv["typing"] = float(l.float())
        elif cmd == "disconnect":
            rv["who"] = l.word() or "stranger"
        l.expect_eol()
        return rv

    def _moegle_execute(p):
        cmd = p["cmd"]
        if cmd == "open": moegle_open()
        elif cmd == "close": moegle_close()
        elif cmd == "connect": moegle_connect()
        elif cmd == "disconnect": moegle_disconnect(p["who"])
        elif cmd == "newchat": moegle_newchat()
        elif cmd == "error": moegle_error(p["text"])
        elif cmd == "stranger": moegle_stranger(p["text"], p["typing"])
        elif cmd == "me": moegle_me(p["text"])
        elif cmd == "system": moegle_system(p["text"])
        elif cmd == "time": store.moegle_clock = p["text"]

    def _moegle_lint(p):
        if p["cmd"] not in MOEGLE_COMMANDS:
            renpy.error("unknown moegle command %r (expected one of: %s)" % (p["cmd"], ", ".join(MOEGLE_COMMANDS)))
        if p["cmd"] == "time" and not _moegle_re.match(r"^\d\d:\d\d$", p["text"] or ""):
            renpy.error("moegle time should look like \"05:41\", got %r" % p["text"])
        if p["cmd"] == "disconnect" and p["who"] not in ("stranger", "me"):
            renpy.error("moegle disconnect takes 'stranger' or 'me'")

    renpy.register_statement("moegle", parse=_moegle_parse, execute=_moegle_execute, lint=_moegle_lint)


init -2 python:

    # Emoticons missing from the chat font -> inline images.
    MOEGLE_EMOTES = {
        "ಠ_ಠ": "{image=gui/moegle/emote_look.png}",
    }

    def _moegle_escape(s):
        # Log lines are shown with substitute False, so only {tags} need escaping.
        s = s.replace("{", "{{")
        for emote, img in MOEGLE_EMOTES.items():
            s = s.replace(emote, img)
        return s

    def moegle_line_markup(entry):
        """Turns one log entry into Text markup (Pesterchum-style)."""
        kind, clock, text = entry
        if kind == "system":
            return "{color=#6d6d6d}-- %s --{/color}" % _moegle_escape(text)
        if kind == "error":
            return "{color=#d4231a}-- %s --{/color}" % _moegle_escape(text)
        name, tag, color = MOEGLE_ME if kind == "me" else MOEGLE_STRANGER
        return "{color=#8a8a8a}[%s]{/color} {color=%s}%s: %s{/color}" % (
            clock, color, tag, _moegle_escape(text))

    def _moegle_add(kind, text):
        store.moegle_log = store.moegle_log + [(kind, store.moegle_clock, text)]
        moegle_scroll_bottom()

    def moegle_scroll_bottom():
        # The viewport clamps this to the bottom on its next render.
        moegle_yadj.value = float("inf")
        renpy.restart_interaction()

    def moegle_hide_textbox():
        # Hide the narration box while the chat itself is "talking".
        if store._window:
            _window_hide(None)

    def moegle_wait_click():
        store.moegle_waiting = True
        renpy.pause()
        store.moegle_waiting = False

    ## The actual behaviours behind each `moegle` sub-command ##################

    def moegle_open():
        store.moegle_active = True
        store.quick_menu = False
        renpy.show_screen("moegle")
        renpy.with_statement(Dissolve(0.6))

    def moegle_close():
        store.moegle_active = False
        store.quick_menu = True
        renpy.hide_screen("moegle")
        renpy.with_statement(Dissolve(0.6))

    def moegle_connect():
        moegle_hide_textbox()
        me, me_tag, _ = MOEGLE_ME
        st, st_tag, _ = MOEGLE_STRANGER
        store.moegle_connected = True
        store.moegle_recent = (store.moegle_recent + [(st, "online")])[-11:]
        _moegle_add("system", "%s [%s] began chatting with a random stranger [%s] at %s" % (me, me_tag, st_tag, store.moegle_clock))
        _moegle_add("system", "you're now chatting with a random stranger. say hi!")
        renpy.pause(0.6)

    def moegle_disconnect(who="stranger"):
        moegle_hide_textbox()
        me, me_tag, _ = MOEGLE_ME
        st, st_tag, _ = MOEGLE_STRANGER
        store.moegle_typing = False
        store.moegle_connected = False
        if store.moegle_recent:
            status = "you disconnected" if who == "me" else "disconnected"
            store.moegle_recent = store.moegle_recent[:-1] + [(st, status)]
        if who == "me":
            _moegle_add("system", "%s [%s] ceased chatting with %s [%s] at %s" % (me, me_tag, st, st_tag, store.moegle_clock))
        else:
            _moegle_add("system", "%s [%s] ceased chatting with %s [%s] at %s" % (st, st_tag, me, me_tag, store.moegle_clock))
        moegle_wait_click()

    def moegle_stranger(text, typing=None):
        moegle_hide_textbox()
        if typing is None:
            typing = min(3.5, 0.6 + len(text) * 0.04)
        store.moegle_typing = True
        moegle_scroll_bottom()
        renpy.pause(typing)
        store.moegle_typing = False
        _moegle_add("stranger", text)
        renpy.sound.play(MOEGLE_PING)
        moegle_wait_click()

    def moegle_me(text):
        moegle_hide_textbox()
        store.moegle_draft = text
        # The log shrinks to make room for a long message; keep it pinned
        # to the newest line.
        moegle_scroll_bottom()
        renpy.pause(len(text) / float(MOEGLE_TYPE_CPS) + 0.45)
        store.moegle_sending = True
        renpy.pause(0.12, hard=True)
        store.moegle_sending = False
        store.moegle_draft = ""
        _moegle_add("me", text)
        renpy.sound.play(MOEGLE_PING)
        renpy.pause(0.35)

    def moegle_system(text):
        moegle_hide_textbox()
        _moegle_add("system", text)
        moegle_wait_click()

    def moegle_newchat():
        moegle_hide_textbox()
        st = MOEGLE_STRANGER[0]
        # Whoever we were talking to is now in the history list.
        if store.moegle_recent and store.moegle_recent[-1][1] == "online":
            store.moegle_recent = store.moegle_recent[:-1] + [(st, "you skipped")]
        store.moegle_typing = False
        store.moegle_newchat_flash = True
        renpy.sound.play("audio/dialogueclick.mp3")
        renpy.pause(0.15, hard=True)
        store.moegle_newchat_flash = False
        store.moegle_log = []
        moegle_scroll_bottom()
        renpy.pause(0.35, hard=True)
        moegle_connect()

    def moegle_error(text):
        moegle_hide_textbox()
        st = MOEGLE_STRANGER[0]
        store.moegle_typing = False
        store.moegle_draft = ""
        # BZZT: static + shake.
        store.moegle_bzzt = True
        renpy.sound.play("audio/bzzt.wav")
        renpy.pause(0.55, hard=True)
        store.moegle_bzzt = False
        store.moegle_connected = False
        if store.moegle_recent:
            store.moegle_recent = store.moegle_recent[:-1] + [(st, "connection lost")]
        _moegle_add("error", text)
        renpy.call_screen("moegle_error", text)

    MOEGLE_FIELD_W = 368     # input box width
    MOEGLE_FIELD_PAD = 6     # input box inner padding (x)
    MOEGLE_FIELD_MIN_H = 24  # one-line input box height
    MOEGLE_LOG_H = 470       # chat log height when the input box is one line

    def moegle_field_height(draft):
        """Height the input box needs so a long message wraps inside it
        instead of spilling over its border."""
        if not draft:
            return MOEGLE_FIELD_MIN_H
        t = Text(draft, style="moegle_log_text", substitute=False)
        w, h = t.size(width=MOEGLE_FIELD_W - 2 * MOEGLE_FIELD_PAD, height=400)
        return max(MOEGLE_FIELD_MIN_H, int(h) + 10)

    moegle_yadj = ui.adjustment()


## Images #####################################################################

image moegle_title = "gui/moegle/title.png"
image moegle_mascots = "gui/moegle/mascots.png"

transform moegle_blink:
    alpha 1.0
    pause 0.5
    alpha 0.0
    pause 0.4
    repeat

transform moegle_dot(delay):
    # One of the three "Stranger is typing..." dots; each starts a bit later.
    alpha 0.0
    pause delay
    block:
        alpha 1.0
        pause 0.9
        alpha 0.0
        pause 0.45
        repeat


## Styles #####################################################################

style moegle_px is default:
    font MOEGLE_FONT
    size 11
    color "#000000"
    antialias False
    outlines []

style moegle_label is moegle_px:
    color "#5a3700"

style moegle_btn is default:
    background Frame("gui/moegle/btn.png", 3, 3)
    padding (6, 3)
    xminimum 20

style moegle_btn_text is moegle_px:
    xalign 0.5

style moegle_log_text is default:
    font MOEGLE_FONT
    size 12
    color "#3b3b3b"
    line_spacing 2
    outlines []


## The client #################################################################

screen moegle():
    tag moegle
    # Below the say/choice screens, so narration and reply suggestions sit on top.
    zorder -10

    # Laptop desktop behind the windows.
    add Solid("#151821")

    fixed:
        at (moegle_shake if moegle_bzzt else moegle_still)
        use moegle_main_window
        use moegle_chat_window

    if moegle_bzzt:
        add "moegle_static"


screen moegle_main_window():
    style_prefix "moegle"

    frame:
        background Frame("gui/moegle/win.png", 6, 6)
        xpos 14 ypos 14 xsize 268 ysize 572
        padding (10, 6)

        vbox:
            spacing 4
            xfill True

            text "CLIENT  PROFILE  HELP" style "moegle_px" size 10

            add "moegle_title" xalign 0.5

            # Mascot box
            frame:
                background Frame("gui/moegle/panel.png", 3, 3)
                xfill True ysize 80
                padding (6, 4)
                hbox:
                    align (0.5, 0.5)
                    spacing 18
                    add "moegle_mascots" yalign 0.5
                    text "RANDOM\nCHAT" style "moegle_px" color "#fff03c" size 12 yalign 0.5

            text "STRANGERS:" style "moegle_label"

            frame:
                background Frame("gui/moegle/panel.png", 3, 3)
                xfill True ysize 214
                padding (6, 5)
                vbox:
                    spacing 2
                    for i, (name, status) in enumerate(moegle_recent):
                        $ live = (status == "online")
                        $ lost = (status == "connection lost")
                        hbox:
                            spacing 5
                            add ("gui/moegle/mood_wired.png" if live else "gui/moegle/mood_bored.png") zoom 0.7 yalign 0.5
                            text name style "moegle_px" color ("#fff03c" if live else "#9a99d6") yalign 0.5
                            text "([status])" style "moegle_px" color ("#7cff7c" if live else ("#ff5a3c" if lost else "#6a6a6a")) size 10 yalign 0.5

            hbox:
                xalign 0.5
                spacing 6
                textbutton "NEW CHAT" style "moegle_btn" text_style "moegle_btn_text":
                    if moegle_newchat_flash:
                        background Frame("gui/moegle/btn_hover.png", 3, 3)
                textbutton "BLOCK" style "moegle_btn" text_style "moegle_btn_text" background Frame("gui/moegle/btn_red.png", 3, 3)
                textbutton "MOEGLE!" style "moegle_btn" text_style "moegle_btn_text"

            text "MYHANDLE:" style "moegle_label"

            hbox:
                spacing 6
                frame:
                    background Frame("gui/moegle/panel.png", 3, 3)
                    xsize 210 padding (6, 4)
                    hbox:
                        spacing 6
                        add "gui/moegle/mood_[moegle_mood].png" yalign 0.5
                        text MOEGLE_ME[0] style "moegle_px" color "#ffffff" yalign 0.5
                frame:
                    background Frame("gui/moegle/btn_red.png", 3, 3)
                    xysize (30, 24)
                    add Solid(MOEGLE_ME[2]) xysize (18, 12) align (0.5, 0.5)

            text "MOOD:" style "moegle_label"

            grid 2 3:
                spacing 3
                xfill True
                for m in ("sleepy", "lonely", "bored", "wired", "anxious", "wretched"):
                    frame:
                        background Frame("gui/moegle/btn_red.png" if m == "wretched" else "gui/moegle/btn.png", 3, 3)
                        xfill True padding (4, 2)
                        hbox:
                            spacing 5
                            add "gui/moegle/mood_[m].png" yalign 0.5
                            # Courier New has no ✓, so borrow it from Ren'Py's bundled DejaVu.
                            text m.upper() + (" {font=DejaVuSans-Bold.ttf}✓{/font}" if moegle_mood == m else "") style "moegle_px" yalign 0.5

            frame:
                background Solid("#121212")
                xfill True ysize 20
                hbox:
                    align (0.5, 0.5)
                    spacing 6
                    add Solid("#5c5c5c") xysize (9, 9) yalign 0.5
                    text "LOG OFF" style "moegle_px" color "#d8d8d8" yalign 0.5


screen moegle_chat_window():
    style_prefix "moegle"

    $ _field_h = moegle_field_height(moegle_draft)

    frame:
        background Frame("gui/moegle/win.png", 6, 6)
        xpos 292 ypos 14 xsize 494 ysize 572
        padding (8, 8)

        vbox:
            spacing 0
            xfill True

            # Tabs
            hbox:
                spacing 3
                frame:
                    background Frame("gui/moegle/tab_idle.png", 3, 3)
                    padding (6, 3)
                    hbox:
                        spacing 5
                        add "gui/moegle/mood_bored.png" zoom 0.8 yalign 0.5
                        text "#moegle_lobby" style "moegle_px" yalign 0.5
                frame:
                    background Frame("gui/moegle/tab.png", 3, 3)
                    padding (6, 3)
                    hbox:
                        spacing 5
                        add "gui/moegle/mood_wired.png" zoom 0.8 yalign 0.5
                        text MOEGLE_STRANGER[0] style "moegle_px" yalign 0.5
                        text "x" style "moegle_px" yalign 0.5

            null height 4

            frame:
                background Frame("gui/moegle/header.png", 2, 2)
                xfill True ysize 26
                text ":: [MOEGLE_STRANGER[0]!q] ::" style "moegle_px" color "#fff6c8" align (0.5, 0.5)

            null height 4

            # Chat log
            frame:
                background Frame("gui/moegle/log.png", 5, 5)
                # The log gives up exactly the height the input box grows by.
                xfill True ysize (MOEGLE_LOG_H - (_field_h - MOEGLE_FIELD_MIN_H))
                padding (10, 8)

                viewport:
                    yadjustment moegle_yadj
                    mousewheel True
                    vbox:
                        spacing 3
                        xfill True
                        for entry in moegle_log:
                            text moegle_line_markup(entry) style "moegle_log_text" substitute False
                        if moegle_typing:
                            hbox:
                                text "Stranger is typing" style "moegle_log_text" color "#9a9a9a"
                                for d in range(3):
                                    text "." style "moegle_log_text" color "#9a9a9a" at moegle_dot(d * 0.3)

                if moegle_waiting:
                    text "▼" style "moegle_log_text" color "#c08a2a" size 11 align (1.0, 1.0) at moegle_blink

            null height 6

            # Input row: the box grows upward for long messages, the buttons
            # stay on its bottom line.
            hbox:
                spacing 6
                frame:
                    background Frame("gui/moegle/btn.png", 3, 3)
                    xysize (30, 24) yalign 1.0
                    add "gui/moegle/mood_sleepy.png" align (0.5, 0.5)
                frame:
                    background Frame("gui/moegle/field.png", 2, 2)
                    xsize MOEGLE_FIELD_W ysize _field_h
                    padding (MOEGLE_FIELD_PAD, 4)
                    if moegle_draft:
                        text moegle_draft style "moegle_log_text" slow_cps MOEGLE_TYPE_CPS substitute False yalign 0.5
                frame:
                    background Frame("gui/moegle/btn_hover.png" if moegle_sending else "gui/moegle/btn.png", 3, 3)
                    xysize (54, 24) yalign 1.0
                    text "==>" style "moegle_px" size 12 align (0.5, 0.5)


## Reply suggestions (used by the choice screen while Moegle is open) #########

screen moegle_choice(items):
    style_prefix "moegle"
    zorder 10

    frame:
        background Frame("gui/moegle/panel.png", 3, 3)
        xpos 336 ypos 542 yanchor 1.0 xsize 372
        padding (8, 6)

        vbox:
            spacing 2
            text "suggested replies:" style "moegle_px" color "#c08a2a" size 10
            for i in items:
                textbutton i.caption:
                    action i.action
                    xfill True
                    padding (6, 3)
                    background None
                    hover_background Solid("#fff03c")
                    text_style "moegle_log_text"
                    text_color "#fff03c"
                    text_hover_color "#000000"


## BZZT + error popup #########################################################

image moegle_static:
    "vfx/static0.png"
    pause 0.05
    "vfx/static1.png"
    pause 0.05
    "vfx/static2.png"
    pause 0.05
    repeat

transform moegle_still:
    xoffset 0 yoffset 0

transform moegle_shake:
    xoffset 0 yoffset 0
    block:
        linear 0.03 xoffset -9 yoffset 3
        linear 0.03 xoffset 7 yoffset -4
        linear 0.03 xoffset -4 yoffset 5
        linear 0.03 xoffset 10 yoffset -2
        linear 0.03 xoffset 0 yoffset 0
        repeat

transform moegle_pop:
    zoom 0.9 alpha 0.0
    easeout 0.15 zoom 1.0 alpha 1.0

screen moegle_error(message):
    modal True
    zorder 20
    style_prefix "moegle"

    add Solid("#0008")

    frame:
        background Frame("gui/moegle/win.png", 6, 6)
        align (0.5, 0.42)
        xsize 420
        padding (8, 8)
        at moegle_pop

        vbox:
            spacing 8
            xfill True
            frame:
                background Frame("gui/moegle/btn_red.png", 3, 3)
                xfill True padding (8, 4)
                text "MOEGLE 6.0 - ERROR" style "moegle_px" color "#fff6c8"
            frame:
                background Frame("gui/moegle/panel.png", 3, 3)
                xfill True padding (12, 12)
                hbox:
                    spacing 12
                    add "gui/moegle/mood_wretched.png" zoom 2 yalign 0.5
                    text message style "moegle_px" color "#fff03c" size 12 yalign 0.5 substitute False
            textbutton "OK":
                style "moegle_btn" text_style "moegle_btn_text"
                xalign 0.5 xminimum 70
                hover_background Frame("gui/moegle/btn_hover.png", 3, 3)
                action Return()
