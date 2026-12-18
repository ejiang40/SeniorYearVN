init python:
    renpy.music.register_channel("ambience", mixer="sfx", loop=True)
    # Netverse's ringtone gets its own looping channel so nothing else
    # (chat pings, clicks) can cut it off or leave it ringing.
    renpy.music.register_channel("ring", mixer="sfx", loop=True)

    # Returning to the main menu silences everything the game might have
    # left running (rain/city ambience, the ringtone, Emi's chime).
    config.main_menu_stop_channels = ["movie", "sound", "voice", "audio", "ambience", "ring"]

    # Loading a save must never resume a ringtone that was mid-ring.
    def _stop_ring_after_load():
        renpy.music.stop(channel="ring")
    config.after_load_callbacks.append(_stop_ring_after_load)
