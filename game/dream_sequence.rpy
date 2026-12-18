## Dream sequence: "When you close your eyes" ##################################
##
## Not part of the main story yet: nothing in script.rpy jumps here. It is
## reachable only from the developer Scene Select (F2). To put it in the story
## later, add `call dream_miki` wherever it belongs.
##
## Graphics live in fx_dream.rpy (visualizer shader, Miki's glowing pieces,
## motes, the box-less `dream` text style).

label dream_miki:
    # Music guard: this scene owns its audio, however it's reached.
    stop ambience fadeout 1.0
    play music "audio/ambient.ogg" fadein 4.0 volume 0.6

    # Cinematic: no quick menu, and no empty textbox during the pauses.
    $ _dream_quick_menu = quick_menu
    $ quick_menu = False
    window hide

    scene black
    show dream_viz at dream_fade_in(6.0)
    show dream_motes at dream_fade_in(8.0)
    # Miki starts invisible; each later `show` eases from wherever she is.
    show dream_miki_echo at dream_echo(0.0, 0.0)
    show dream_miki_head at dream_piece(0, a=0.0, t=0.0)
    show dream_miki_body at dream_piece(1, a=0.0, t=0.0)
    show dream_miki_legs at dream_piece(2, a=0.0, t=0.0)
    with Dissolve(2.0)
    pause 2.5

    dream "..."
    dream "When you close your eyes..."
    dream "..."
    dream "Who do you see?"

    # She surfaces out of the colour, one piece at a time.
    window hide
    show dream_miki_echo at dream_echo(0.35, 6.0)
    show dream_miki_head at dream_piece(0, a=0.9, t=4.0)
    pause 1.2
    show dream_miki_body at dream_piece(1, a=0.85, t=4.0)
    pause 1.0
    show dream_miki_legs at dream_piece(2, a=0.8, t=4.0)
    pause 3.0

    dream "..."
    dream "..."

    dream "Your scent."
    dream "If I were to smell it again, I would know it was you."
    dream "Is that different from remembering what you smelled like?"

    dream "Your face."
    show dream_miki_head at dream_piece(0, a=1.0, t=3.0)
    dream "If I were to see it again, I would know it was you."
    dream "Is that different from remembering what you looked like?"
    show dream_miki_head at dream_piece(0, a=0.9, t=3.0)

    dream "Is that different from remembering what it was like to be near you?"

    # Holding her together...
    show dream_miki_echo at dream_echo(0.5, 3.0)
    dream "I try to keep these pieces of you together."

    # ...and losing her anyway: the three pieces drift apart and dim.
    show dream_miki_head at dream_piece(0, a=0.6, dx=-70, dy=-50, rot=-7.0, t=9.0)
    show dream_miki_body at dream_piece(1, a=0.5, dx=55, dy=10, rot=4.0, t=9.0)
    show dream_miki_legs at dream_piece(2, a=0.45, dx=-30, dy=70, rot=-3.0, t=9.0)
    show dream_miki_echo at dream_echo(0.15, 9.0)
    dream "But, every year, they drift further and further apart."

    dream "..."

    show dream_miki_head at dream_piece(0, a=0.3, dx=-120, dy=-90, rot=-12.0, t=10.0)
    show dream_miki_body at dream_piece(1, a=0.22, dx=100, dy=15, rot=8.0, t=10.0)
    show dream_miki_legs at dream_piece(2, a=0.18, dx=-60, dy=120, rot=-6.0, t=10.0)
    dream "If I'm the only one to remember you, what happens?"

    show dream_miki_head at dream_piece(0, a=0.0, dx=-160, dy=-120, rot=-16.0, t=6.0)
    show dream_miki_body at dream_piece(1, a=0.0, dx=140, dy=20, rot=11.0, t=6.0)
    show dream_miki_legs at dream_piece(2, a=0.0, dx=-90, dy=160, rot=-9.0, t=6.0)
    show dream_miki_echo at dream_echo(0.0, 5.0)
    dream "What happens if I forget you, too?"

    dream "..."
    dream "..."

    # Wake up.
    window hide
    stop music fadeout 5.0
    show dream_viz at dream_fade_out(4.0)
    show dream_motes at dream_fade_out(3.0)
    pause 4.5
    scene black with Dissolve(1.0)
    pause 1.0
    $ quick_menu = _dream_quick_menu
    return
