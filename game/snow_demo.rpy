## Snow tech demo #############################################################
##
## A demo of the snow system (fx_snow.rpy) on the walking-home street from the
## prologue. Not part of the story: reachable only from Scene Select (F2).
##
## Wind and density are driven from the script, so the weather follows the
## writing: a light fall, a gust, a lull, then a heavy, quiet snowfall.

# Same narrator, but a see-through box so the snow on the road stays visible.
define jsnow = Character(None, window_background=Transform("gui/textbox.png", alpha=0.45))

screen snow_demo_tag():
    zorder 50
    text "TECH DEMO · real-time snow":
        xpos 14 ypos 10
        size 12
        color "#ffffff88"
        outlines [(1, "#0008", 0, 0)]

label snow_demo:
    # Music guard: this scene owns its audio, however it's reached.
    stop ambience fadeout 1.0
    play music "audio/OOOOO.mp3" fadein 3.0
    play ambience "<loop 20>cityambience.mp3" volume 0.12

    $ snow_target(wind=0.15, density=0.25)
    $ _snow_quick_menu = quick_menu
    $ quick_menu = False
    window hide
    show screen snow_demo_tag
    scene snow_city with Dissolve(3.0)
    pause 4.0

    jsnow "...It's snowing."
    jsnow "The same street I always walk home on."
    jsnow "It looks like somewhere else when it's covered like this."

    # A gust: everything leans right, then settles.
    $ snow_target(wind=1.6, density=0.55)
    jsnow "The wind picks up, and the snow comes at me sideways."
    jsnow "I pull my collar up."
    $ snow_target(wind=-0.4, density=0.45)
    jsnow "Then it turns around, like it changed its mind."

    # Lull.
    $ snow_target(wind=0.05, density=0.2)
    window hide
    pause 5.0

    jsnow "Under the streetlights, every flake glows for a second before it's gone."
    jsnow "It snowed so much that night, too."

    # Heavy, quiet snowfall to close.
    $ snow_target(wind=0.3, density=1.0)
    jsnow "The cars go quiet. The road goes white."
    jsnow "For a moment, the whole city is holding its breath."

    window hide
    pause 8.0

    stop music fadeout 4.0
    stop ambience fadeout 4.0
    scene black with Dissolve(3.0)
    hide screen snow_demo_tag
    $ quick_menu = _snow_quick_menu
    pause 1.0
    return
