## Boot splash ################################################################
##
## Runs once when the game starts, before the main menu:
## white -> logo fades in -> hold -> fades back to white -> main menu.
## Clicking or pressing a key skips the hold.

image rvn_logo = "images/rvn_logo.png"

transform splash_logo:
    xalign 0.5 yalign 0.5
    # Fit the portrait logo inside the screen with a little breathing room.
    fit "contain" xysize (config.screen_width, int(config.screen_height * 0.94))
    # Very slow push-in while it's on screen.
    zoom 0.97
    linear 6.0 zoom 1.0

# Fade from the white splash into the main menu.
define config.end_splash_transition = Dissolve(1.2)

label splashscreen:
    # Developers can turn the splash off from the Scene Select menu.
    if config.developer and persistent.dev_skip_splash:
        return

    scene white
    $ renpy.pause(0.6, hard=True)

    show rvn_logo at splash_logo
    with Dissolve(1.5)

    $ renpy.pause(2.5)

    hide rvn_logo
    with Dissolve(1.2)

    $ renpy.pause(0.4, hard=True)
    return
