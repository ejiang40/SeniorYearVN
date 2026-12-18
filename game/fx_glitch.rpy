## Glitch text ################################################################
##
## {glitch}text{/glitch}        scrambles the enclosed text every few frames
## {glitch=0.6}text{/glitch}    0.0 - 1.0, how violently (default 0.45)
##
## Each character becomes its own displayable that keeps its original width
## (so the line never jumps around), but randomly swaps to other glyphs,
## jitters vertically and splits into red/cyan ghost copies, like a broken
## signal. Works with the typewriter effect, auto-forward and the history log.

init -5 python:

    import random as _glitch_random

    # Glyphs to scramble into. Half-width katakana (all present in Kosugi) read
    # as corrupted data but stay one letter wide, so they don't overlap.
    GLITCH_POOL = (
        "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghkmnpqrstuvwxyz0123456789"
        "#$%&@!?/\\|<>=+*~^"
        "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ"
    )

    class GlitchChar(renpy.Displayable):

        FRAME = 0.055  # seconds between scramble steps

        def __init__(self, char, strength=0.45, **kwargs):
            super(GlitchChar, self).__init__(**kwargs)
            self.char = char
            self.strength = strength
            # Each character gets its own seed so neighbours don't flicker in sync.
            self.seed = _glitch_random.randint(0, 1 << 30)
            self._cache = {}

        def _text(self, ch, color):
            key = (ch, color)
            t = self._cache.get(key)
            if t is None:
                t = Text(ch, font=gui.text_font, size=gui.text_size, color=color,
                         outlines=gui.dialogue_text_outlines if color == gui.text_color else [])
                if len(self._cache) > 64:
                    self._cache.clear()
                self._cache[key] = t
            return t

        def render(self, width, height, st, at):
            base = renpy.render(self._text(self.char, gui.text_color), width, height, st, at)
            w, h = base.get_size()
            rv = renpy.Render(w, h)

            if self.char.isspace():
                return rv

            step = int(st / self.FRAME)
            rng = _glitch_random.Random(self.seed * 7919 + step)
            s = self.strength

            ch = self.char
            if rng.random() < 0.25 + 0.5 * s:
                ch = rng.choice(GLITCH_POOL)

            dy = 0
            if rng.random() < 0.35 * s:
                dy = rng.choice((-3, -2, -1, 1, 2, 3))

            # Chromatic split: red one way, cyan the other.
            if rng.random() < 0.15 + 0.4 * s:
                off = rng.choice((1, 2, 3))
                for color, dx in (("#ff2a4dcc", -off), ("#29f3ffcc", off)):
                    ghost = renpy.render(self._text(ch, color), width, height, st, at)
                    gw = ghost.get_size()[0]
                    rv.blit(ghost, ((w - gw) / 2 + dx, dy))

            # Occasionally drop the glyph entirely for a frame (signal loss).
            if rng.random() > 0.06 * s:
                glyph = renpy.render(self._text(ch, gui.text_color), width, height, st, at)
                gw = glyph.get_size()[0]
                rv.blit(glyph, ((w - gw) / 2, dy))

            renpy.redraw(self, self.FRAME)
            return rv

        def visit(self):
            return list(self._cache.values())


    def glitch_tag(tag, argument, contents):
        strength = float(argument) if argument else 0.45
        rv = []
        for kind, text in contents:
            if kind == renpy.TEXT_TEXT:
                for ch in text:
                    rv.append((renpy.TEXT_DISPLAYABLE, GlitchChar(ch, strength)))
            else:
                rv.append((kind, text))
        return rv

    config.custom_text_tags["glitch"] = glitch_tag
