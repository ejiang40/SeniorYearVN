## NETVERSE ###################################################################
##
## The video-call app Jack and Emi switch to after Moegle. Same retro-pixel
## UI language as Moegle, but in Netverse's own dark slate + teal colours.
## Script it with the custom `netverse` statement:
##
##   netverse ring "Emi"        incoming-call popup; waits for the player to
##                              click ACCEPT, then opens the call window
##   netverse mycam on|off      Jack's webcam
##   netverse theircam on|off   the other person's webcam
##   netverse prop spoon|none   something on Emi's head
##   netverse chaos on|off      she shakes her camera around wildly
##   netverse focus on|off      slow push-in on her feed (Jack staring)
##   netverse doze              she nods off: feed dims, she sinks a little
##   netverse hangup            close the laptop / end the call
##
## Both webcam feeds are composed live: a darkened, blurred room, the
## character sprite graded like a cheap webcam at night (dark, cool, soft),
## monitor light on the face, animated sensor grain and a vignette.

# Netverse is a different app, so it keeps its own monospace font.
define NV_FONT = "fonts/DejaVuSansMono-Bold.ttf"
define NV_TILE_W = 476
define NV_TILE_H = 326

default nv_open = False
default nv_peer = "Emi"
default nv_mycam = True
default nv_theircam = False
default nv_prop = None
default nv_chaos = False
default nv_focus = False
default nv_doze = False
default nv_call_started = 0.0

python early:

    NETVERSE_COMMANDS = ("ring", "mycam", "theircam", "prop", "chaos", "focus", "doze", "hangup")

    def _nv_parse(l):
        cmd = l.word()
        rv = {"cmd": cmd, "arg": None}
        if cmd == "ring":
            rv["arg"] = l.string()
        elif cmd in ("mycam", "theircam", "prop", "focus", "chaos"):
            rv["arg"] = l.word()
        l.expect_eol()
        return rv

    def _nv_execute(p):
        cmd, arg = p["cmd"], p["arg"]
        if cmd == "ring": netverse_ring(arg)
        elif cmd == "mycam": netverse_cam("mine", arg == "on")
        elif cmd == "theircam": netverse_cam("theirs", arg == "on")
        elif cmd == "prop": netverse_prop(None if arg == "none" else arg)
        elif cmd == "chaos": netverse_chaos(arg == "on")
        elif cmd == "focus": netverse_focus(arg == "on")
        elif cmd == "doze": netverse_doze()
        elif cmd == "hangup": netverse_hangup()

    def _nv_lint(p):
        cmd, arg = p["cmd"], p["arg"]
        if cmd not in NETVERSE_COMMANDS:
            renpy.error("unknown netverse command %r (expected one of: %s)" % (cmd, ", ".join(NETVERSE_COMMANDS)))
        if cmd in ("mycam", "theircam", "focus", "chaos") and arg not in ("on", "off"):
            renpy.error("netverse %s takes 'on' or 'off'" % cmd)
        if cmd == "prop" and arg not in ("spoon", "none"):
            renpy.error("netverse prop takes 'spoon' or 'none'")
        if cmd == "ring" and not arg:
            renpy.error("netverse ring needs a caller name in quotes")

    renpy.register_statement("netverse", parse=_nv_parse, execute=_nv_execute, lint=_nv_lint)


init -2 python:

    def _nv_hide_textbox():
        if store._window:
            _window_hide(None)

    def netverse_ring(name):
        _nv_hide_textbox()
        store.nv_peer = name
        renpy.music.play("audio/nv_ring.wav", channel="ring", loop=True)
        renpy.call_screen("netverse_incoming", name)
        renpy.music.stop(channel="ring")
        # Picking up: Moegle goes away, the call window opens.
        if getattr(store, "moegle_active", False):
            store.moegle_active = False
            renpy.hide_screen("moegle")
        store.quick_menu = False
        store.nv_open = True
        store.nv_call_started = renpy.get_game_runtime()
        renpy.show_screen("netverse_call")
        renpy.with_statement(Dissolve(0.5))

    def netverse_cam(who, on):
        if who == "mine":
            store.nv_mycam = on
        else:
            store.nv_theircam = on
        renpy.with_statement(Dissolve(0.35))

    def netverse_prop(prop):
        store.nv_prop = prop
        renpy.with_statement(Dissolve(0.25))

    def netverse_chaos(on):
        store.nv_chaos = on
        renpy.restart_interaction()

    def netverse_focus(on):
        store.nv_focus = on
        renpy.restart_interaction()

    def netverse_doze():
        store.nv_doze = True
        renpy.with_statement(Dissolve(1.5))

    def netverse_hangup():
        _nv_hide_textbox()
        # Closing the laptop cuts the call audio (ringtone, Emi's chime).
        renpy.music.stop(channel="ring")
        renpy.music.stop(channel="audio", fadeout=1.5)
        store.nv_open = False
        store.quick_menu = True
        renpy.hide_screen("netverse_call")
        renpy.with_statement(Dissolve(0.8))
        for k, v in (("nv_mycam", True), ("nv_theircam", False), ("nv_prop", None),
                     ("nv_chaos", False), ("nv_focus", False), ("nv_doze", False)):
            setattr(store, k, v)

    def nv_call_timer(st, at):
        secs = max(0, int(renpy.get_game_runtime() - store.nv_call_started))
        return Text("%02d:%02d" % (secs // 60, secs % 60), style="nv_px", color="#3fe0c5"), 1.0


## Webcam look ################################################################

image nv_grain:
    "vfx/grain0.png"
    pause 0.06
    "vfx/grain1.png"
    pause 0.06
    "vfx/grain2.png"
    pause 0.06
    repeat

image nv_timer = DynamicDisplayable(nv_call_timer)

# Cheap webcam in a dark room, lit by a monitor: dark, cool, soft, a bit flat.
transform nv_webcam_grade:
    matrixcolor TintMatrix("#b9c6f2") * SaturationMatrix(0.72) * ContrastMatrix(0.88) * BrightnessMatrix(-0.24)
    blur 1.4

transform nv_jack_grade:
    matrixcolor TintMatrix("#8aa6ff") * BrightnessMatrix(-0.25)
    blur 1.5

transform nv_room_grade:
    matrixcolor TintMatrix("#6f6a8a") * SaturationMatrix(0.5) * BrightnessMatrix(-0.42)
    blur 6

transform nv_sensor_grain:
    alpha 0.10
    xysize (NV_TILE_W, NV_TILE_H)

transform nv_feed_clip:
    crop (0, 0, NV_TILE_W, NV_TILE_H)

# Emi framed as a laptop webcam would: head and shoulders, slightly off-centre.
transform nv_emi_frame:
    zoom 0.5
    xpos 20 ypos 14

transform nv_idle_sway:
    # Nobody holds perfectly still on a call.
    rotate_pad False transform_anchor True anchor (0.5, 0.5) pos (0.5, 0.5)
    xoffset 0 yoffset 0 rotate 0
    parallel:
        ease 3.2 xoffset 4
        ease 2.8 xoffset -3
        repeat
    parallel:
        ease 4.1 yoffset 2 rotate 0.6
        ease 3.7 yoffset -1 rotate -0.4
        repeat

transform nv_chaos_shake:
    rotate_pad False transform_anchor True anchor (0.5, 0.5) pos (0.5, 0.5)
    rotate 0
    block:
        linear 0.05 xoffset -38 yoffset 12 rotate -7
        linear 0.05 xoffset 30 yoffset -16 rotate 6
        linear 0.04 xoffset -20 yoffset 24 rotate -10
        linear 0.06 xoffset 44 yoffset -6 rotate 9
        linear 0.05 xoffset -10 yoffset -20 rotate -4
        repeat

transform nv_doze_sink:
    rotate_pad False transform_anchor True anchor (0.5, 0.5) pos (0.5, 0.5)
    ease 2.5 yoffset 26 rotate 4.0

transform nv_focus_push(on):
    zoom (1.0)
    xanchor 0.5 yanchor 0.38 xpos 0.5 ypos 0.38
    ease 6.0 zoom (1.14 if on else 1.0)

transform nv_spoon_on_head:
    # Balanced upside-down on the crown of her head.
    zoom 0.9 xpos 234 ypos -38 rotate -6

transform nv_face_light:
    xcenter 236 ycenter 170 zoom 0.75
    blend "add"
    matrixcolor TintMatrix("#8fb4ff")
    alpha 0.10
    block:
        ease 1.7 alpha 0.14
        ease 2.2 alpha 0.08
        repeat

transform nv_doze_dim:
    matrixcolor BrightnessMatrix(-0.18) * SaturationMatrix(0.8)

transform nv_vignette_fit:
    xysize (NV_TILE_W, NV_TILE_H)
    alpha 0.9

transform nv_pop_in:
    yoffset 30 alpha 0.0
    easeout 0.3 yoffset 0 alpha 1.0


## Feeds ######################################################################

screen nv_emi_feed():
    fixed:
        xysize (NV_TILE_W, NV_TILE_H)
        at (nv_doze_dim if nv_doze else nv_identity)

        add "bgs/emi_kitchen.jpg" at nv_room_grade xysize (NV_TILE_W + 40, NV_TILE_H + 24) xoffset -20 yoffset -12

        fixed:
            xysize (NV_TILE_W, NV_TILE_H)
            at nv_focus_push(nv_focus)

            fixed:
                xysize (NV_TILE_W, NV_TILE_H)
                at (nv_chaos_shake if nv_chaos else (nv_doze_sink if nv_doze else nv_idle_sway)), nv_webcam_grade

                add "sprites/emi/emi_base.png" at nv_emi_frame
                if nv_prop == "spoon":
                    add "gui/netverse/spoon.png" at nv_spoon_on_head

            add "vfx/glow_soft.png" at nv_face_light

        if nv_chaos:
            add Solid("#ffffff") alpha 0.05

        add "nv_grain" at nv_sensor_grain
        add "vfx/vignette.png" at nv_vignette_fit

        if nv_doze:
            text "z z z" style "nv_px" color "#9fb3ff" size 14 xpos 300 ypos 60 at nv_zzz


screen nv_jack_feed(w, h):
    fixed:
        xysize (w, h)
        add Solid("#0b0e18")
        add "bgs/room_bg_day.jpg" at nv_room_grade xysize (w + 30, h + 20) xoffset -15 yoffset -10
        add "sprites/jack/jack_silhouette_placeholder.jpg" at nv_jack_grade fit "contain" xysize (w, int(h * 1.6)) xalign 0.5 ypos int(h * 0.06)
        add "nv_grain" at Transform(alpha=0.12, xysize=(w, h))
        add "vfx/vignette.png" xysize (w, h)


screen nv_cam_off(name, avatar, w, h):
    fixed:
        xysize (w, h)
        add Solid("#090b12")
        vbox:
            align (0.5, 0.5)
            spacing 8
            add avatar xalign 0.5 zoom (1.0 if w > 300 else 0.7)
            text "[name!q]'s camera is off" style "nv_px" color "#7f8bb0" xalign 0.5


transform nv_identity:
    xoffset 0

transform nv_zzz:
    alpha 0.0 yoffset 0
    block:
        ease 1.0 alpha 1.0 yoffset -6
        ease 1.2 alpha 0.0 yoffset -14
        yoffset 0
        pause 0.4
        repeat


## Styles #####################################################################

style nv_px is default:
    font NV_FONT
    size 11
    color "#cfe0ff"
    antialias False
    outlines []

style nv_btn is default:
    background Frame("gui/netverse/btn.png", 3, 3)
    padding (10, 4)

style nv_btn_text is nv_px:
    xalign 0.5


## Incoming call popup ########################################################

screen netverse_incoming(name):
    modal True
    zorder 20

    frame:
        background Frame("gui/netverse/win.png", 6, 6)
        xalign 0.5 yalign 0.45
        xsize 330
        padding (10, 8)
        at nv_pop_in

        vbox:
            spacing 8
            xfill True
            hbox:
                add "gui/netverse/title.png" yalign 0.5
                text "  incoming call" style "nv_px" color "#7f8bb0" yalign 0.5
            frame:
                background Frame("gui/netverse/tile.png", 3, 3)
                xfill True padding (12, 10)
                hbox:
                    spacing 14
                    add "gui/netverse/avatar_emi.png" yalign 0.5
                    vbox:
                        yalign 0.5
                        spacing 4
                        text "[name!q]" style "nv_px" color "#ffffff" size 14
                        text "is video calling you..." style "nv_px"
            hbox:
                xalign 0.5
                spacing 14
                frame:
                    style "nv_btn"
                    background Frame("gui/netverse/btn_off.png", 3, 3)
                    text "DECLINE" style "nv_btn_text" color "#9a9a9a"
                textbutton "ACCEPT":
                    style "nv_btn" text_style "nv_btn_text"
                    background Frame("gui/netverse/btn_go.png", 3, 3)
                    hover_background Frame("gui/netverse/bar.png", 3, 3)
                    text_color "#00140f" text_hover_color "#3fe0c5"
                    action Return(True)


## The call window ############################################################

screen netverse_call():
    zorder -10

    add Solid("#151821")

    frame:
        background Frame("gui/netverse/win.png", 6, 6)
        xpos 30 ypos 12 xsize 740 ysize 424
        padding (10, 8)

        vbox:
            spacing 6
            xfill True

            # Title bar
            hbox:
                xfill True
                hbox:
                    spacing 10
                    add "gui/netverse/title.png" yalign 0.5
                    text "call with [nv_peer!q]" style "nv_px" color "#7f8bb0" yalign 0.5
                hbox:
                    xalign 1.0
                    spacing 6
                    add Solid("#ff3b3b") xysize (8, 8) yalign 0.5
                    text "LIVE" style "nv_px" color "#ff6b6b" yalign 0.5
                    add "nv_timer" yalign 0.5

            hbox:
                spacing 8

                # Main tile: the other person, or yourself while their camera is off.
                frame:
                    background Frame("gui/netverse/tile.png", 3, 3)
                    padding (2, 2)
                    xysize (NV_TILE_W + 4, NV_TILE_H + 4)
                    fixed:
                        xysize (NV_TILE_W, NV_TILE_H)
                        at nv_feed_clip
                        if nv_theircam:
                            use nv_emi_feed
                        elif nv_mycam:
                            use nv_jack_feed(NV_TILE_W, NV_TILE_H)
                        else:
                            use nv_cam_off(nv_peer, "gui/netverse/avatar_emi.png", NV_TILE_W, NV_TILE_H)
                    frame:
                        background Solid("#000a")
                        align (0.0, 1.0) padding (6, 2)
                        text ("[nv_peer!q]" if (nv_theircam or not nv_mycam) else "you") style "nv_px" color "#ffffff"

                # Side column
                vbox:
                    spacing 6
                    xsize 226

                    frame:
                        background Frame("gui/netverse/tile_idle.png", 3, 3)
                        padding (2, 2)
                        xysize (226, 150)
                        fixed:
                            xysize (222, 146)
                            at Transform(crop=(0, 0, 222, 146))
                            if nv_theircam and nv_mycam:
                                use nv_jack_feed(222, 146)
                            elif not nv_theircam and nv_mycam:
                                use nv_cam_off(nv_peer, "gui/netverse/avatar_emi.png", 222, 146)
                            else:
                                use nv_cam_off("Jack", "gui/netverse/avatar_jack.png", 222, 146)
                        frame:
                            background Solid("#000a")
                            align (0.0, 1.0) padding (6, 2)
                            text ("you" if nv_theircam or not nv_mycam else "[nv_peer!q]") style "nv_px" color "#ffffff"

                    frame:
                        background Frame("gui/netverse/tile_idle.png", 3, 3)
                        xfill True padding (8, 6)
                        vbox:
                            spacing 4
                            text "IN CALL (2)" style "nv_px" color "#3fe0c5"
                            hbox:
                                spacing 6
                                add Solid("#7cff7c") xysize (7, 7) yalign 0.5
                                text "[nv_peer!q]" style "nv_px" color "#ffffff" yalign 0.5
                                text ("idle" if nv_doze else "") style "nv_px" color "#7f8bb0" yalign 0.5
                            hbox:
                                spacing 6
                                add Solid("#7cff7c") xysize (7, 7) yalign 0.5
                                text "Jack (you)" style "nv_px" color "#ffffff" yalign 0.5

                    frame:
                        background Frame("gui/netverse/tile_idle.png", 3, 3)
                        xfill True padding (8, 6)
                        hbox:
                            spacing 8
                            text "SIGNAL" style "nv_px" color "#7f8bb0" yalign 1.0
                            for n, hgt in enumerate((5, 8, 11, 14)):
                                add Solid("#3fe0c5" if n < 3 else "#2a3550") xysize (5, hgt) yalign 1.0

            # Controls
            hbox:
                xalign 0.5
                spacing 10
                frame:
                    style "nv_btn"
                    hbox:
                        spacing 6
                        add "gui/netverse/ic_mic.png" yalign 0.5
                        text "MIC" style "nv_btn_text" yalign 0.5
                frame:
                    style "nv_btn"
                    background Frame("gui/netverse/btn.png" if nv_mycam else "gui/netverse/btn_off.png", 3, 3)
                    hbox:
                        spacing 6
                        add "gui/netverse/ic_cam.png" yalign 0.5
                        text ("CAM" if nv_mycam else "CAM OFF") style "nv_btn_text" yalign 0.5
                frame:
                    style "nv_btn"
                    background Frame("gui/netverse/btn_red.png", 3, 3)
                    hbox:
                        spacing 6
                        add "gui/netverse/ic_end.png" yalign 0.5
                        text "END" style "nv_btn_text" color "#fff6f0" yalign 0.5
