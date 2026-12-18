## Jack's room at night: vignette + wavering screen light ######################
##
## `scene bg room_night_lit` = the tinted room, plus:
##   - cool monitor/laptop light that wavers irregularly, like a screen showing
##     a game and a video call (two glows on different, non-repeating rhythms)
##   - faint moonlight through the window, breathing very slowly
##   - a soft vignette that pulls the eye to the middle of the room
## All of it is additive light or a soft overlay, so it stays subtle.

image fx_glow = "vfx/glow_soft.png"
image fx_vignette = "vfx/vignette.png"

# Monitor on the desk (left): small, close, flickery.
transform glow_monitor:
    xcenter 215 ycenter 250
    zoom 0.85
    blend "add"
    matrixcolor TintMatrix("#5f86ff")
    alpha 0.22
    block:
        ease 1.6 alpha 0.27
        ease 0.9 alpha 0.19
        linear 0.06 alpha 0.31
        linear 0.10 alpha 0.21
        ease 2.3 alpha 0.25
        ease 1.1 alpha 0.18
        linear 0.05 alpha 0.29
        ease 1.7 alpha 0.22
        repeat

# Laptop light spilling onto the bed (where Jack is): bigger, softer, slower.
transform glow_laptop:
    xcenter 500 ycenter 360
    zoom 1.25
    blend "add"
    matrixcolor TintMatrix("#7a9cff")
    alpha 0.12
    block:
        ease 2.7 alpha 0.16
        ease 1.9 alpha 0.10
        linear 0.08 alpha 0.18
        ease 3.1 alpha 0.13
        ease 1.4 alpha 0.09
        repeat
    parallel:
        ease 5.3 xoffset 6
        ease 4.7 xoffset -4
        repeat

# Moonlight through the window: barely there, very slow.
transform glow_window:
    xcenter 280 ycenter 170
    zoom 0.9
    blend "add"
    matrixcolor TintMatrix("#a9b8e8")
    alpha 0.07
    block:
        ease 6.0 alpha 0.10
        ease 7.0 alpha 0.06
        repeat

transform vignette_breathe:
    alpha 0.92
    block:
        ease 4.5 alpha 1.0
        ease 5.5 alpha 0.88
        repeat

image bg room_night_lit = Fixed(
    "bg room_night",
    At("fx_glow", glow_window),
    At("fx_glow", glow_monitor),
    At("fx_glow", glow_laptop),
    At("fx_vignette", vignette_breathe),
    xysize=(800, 600),
)
