## Dream visualizer ###########################################################
##
## A real-time GLSL shader in the spirit of 2000s music visualizers (Winamp
## MilkDrop, Windows Media Player "Alchemy"): a slow pastel plasma folded into
## a 6-way kaleidoscope, a swirling zoom tunnel and soft pulsing rings, all
## computed per pixel on the GPU every frame.
##
## Use it as an image:   show dream_viz
## or as a displayable:  DreamViz(speed=1.0)

init python:

    renpy.register_shader("rvn.dreamviz", variables="""
        uniform float u_t;
        uniform vec2 u_model_size;
        attribute vec4 a_position;
        varying vec2 v_uv;
    """, vertex_300="""
        v_uv = a_position.xy / u_model_size;
    """, fragment_300="""
        vec2 p = (v_uv - 0.5) * vec2(u_model_size.x / u_model_size.y, 1.0);
        float t = u_t;

        float r = length(p);
        float a = atan(p.y, p.x);

        // Swirl that tightens toward the centre and slowly changes direction.
        a += 0.35 * sin(t * 0.13) + (0.15 / (r + 0.35)) * sin(t * 0.07);

        // 6-fold kaleidoscope.
        float seg = 6.2831853 / 6.0;
        a = mod(a, seg);
        a = abs(a - seg * 0.5);
        vec2 q = vec2(cos(a), sin(a)) * r;

        // Zoom tunnel coordinate (things stream outward from the centre).
        float z = 0.35 / (r + 0.08) + t * 0.12;

        // Layered plasma.
        float v = sin(q.x * 6.0 + t * 0.6)
                + sin(q.y * 7.0 - t * 0.45)
                + sin((q.x + q.y) * 5.0 + t * 0.3)
                + sin(z * 5.0) * smoothstep(0.04, 0.3, r);
        v += 0.3 * sin(length(q * 8.0) - t * 1.2);
        v *= 0.25;

        // Pastel palette: deep violet shadows, lilac and rose highlights,
        // with an aqua shimmer running through the folds.
        vec3 deep  = vec3(0.16, 0.10, 0.32);
        vec3 lilac = vec3(0.70, 0.62, 1.00);
        vec3 rose  = vec3(1.00, 0.70, 0.88);
        vec3 aqua  = vec3(0.60, 0.92, 0.96);
        float hue = 0.5 + 0.5 * sin(v * 3.14159 + t * 0.15);
        vec3 col = mix(deep, mix(lilac, rose, hue), smoothstep(-0.7, 0.7, v));
        col = mix(col, aqua, 0.35 * pow(0.5 + 0.5 * sin(v * 6.0 - t * 0.4), 4.0));

        // Soft rings streaming down the tunnel.
        float ring = 1.0 - smoothstep(0.0, 0.08, abs(fract(z * 0.9) - 0.5) - 0.40);
        col += 0.05 * ring * smoothstep(0.08, 0.35, r);

        // Dreamy haze toward lavender-white, with a faint glow in the middle.
        col = mix(col, vec3(0.92, 0.86, 1.0), 0.10);
        col += 0.10 * exp(-r * r * 5.0);

        // Vignette, kept dim so the words stay readable.
        col *= smoothstep(1.2, 0.15, r);
        col *= 0.72;

        gl_FragColor = vec4(col, 1.0);
    """)

    class DreamViz(renpy.Displayable):
        """Full-screen visualizer; animates continuously."""

        def __init__(self, speed=1.0, **kwargs):
            super(DreamViz, self).__init__(**kwargs)
            self.speed = speed
            self.base = Solid("#000")

        def render(self, width, height, st, at):
            w, h = config.screen_width, config.screen_height
            child = renpy.render(self.base, w, h, st, at)
            rv = renpy.Render(w, h)
            rv.mesh = True
            rv.add_shader("rvn.dreamviz")
            rv.add_uniform("u_t", at * self.speed)
            rv.blit(child, (0, 0))
            renpy.redraw(self, 0)
            return rv


image dream_viz = DreamViz(speed=1.0)


## Miki, as glowing pencil lines in three pieces that can drift apart ##########
## (head / body / legs of the title-screen sketch, gui/main_menu.jpg)

define DREAM_MIKI_W = 295
define DREAM_MIKI_H = 634
define DREAM_MIKI_ZOOM = 0.8
define DREAM_MIKI_TOP = 18

init python:
    def _dream_piece(y0, y1):
        rect = (0, y0, DREAM_MIKI_W, y1 - y0)
        return Fixed(
            Crop(rect, "vfx/dream/miki_glow.png"),
            Crop(rect, "vfx/dream/miki_lines.png"),
            xysize=(DREAM_MIKI_W, y1 - y0))

    DREAM_CUTS = (0, 215, 430, DREAM_MIKI_H)

image dream_miki_head = _dream_piece(DREAM_CUTS[0], DREAM_CUTS[1])
image dream_miki_body = _dream_piece(DREAM_CUTS[1], DREAM_CUTS[2])
image dream_miki_legs = _dream_piece(DREAM_CUTS[2], DREAM_CUTS[3])
image dream_miki_echo = "vfx/dream/miki_glow.png"

# One piece of Miki. `n` is which cut (0 head, 1 body, 2 legs); `a` its target
# opacity; dx/dy/rot where it drifts to; `t` how long the move takes.
transform dream_piece(n, a=0.0, dx=0, dy=0, rot=0.0, t=4.0):
    xanchor 0.5 xpos 0.5
    yanchor 0.0 ypos (DREAM_MIKI_TOP + int(DREAM_CUTS[n] * DREAM_MIKI_ZOOM))
    zoom DREAM_MIKI_ZOOM
    blend "add"
    rotate_pad False transform_anchor True
    parallel:
        ease t alpha a xoffset dx yoffset dy rotate rot
    parallel:
        # Slowly cycling hue, like a visualizer's colour wash.
        matrixcolor HueMatrix(0) * TintMatrix("#ffd9f6")
        linear 14.0 matrixcolor HueMatrix(360) * TintMatrix("#ffd9f6")
        repeat

# A big, faint after-image behind her (visualizer "feedback" trail).
transform dream_echo(a=0.0, t=4.0):
    xanchor 0.5 xpos 0.5 yanchor 0.0 ypos (DREAM_MIKI_TOP - 30)
    zoom DREAM_MIKI_ZOOM * 1.1
    blend "add"
    blur 8
    parallel:
        ease t alpha a
    parallel:
        ease 3.5 zoom DREAM_MIKI_ZOOM * 1.14
        ease 3.5 zoom DREAM_MIKI_ZOOM * 1.08
        repeat


## Floating light motes ########################################################

image dream_mote = At("vfx/glow_soft.png", Transform(zoom=0.045, blend="add", alpha=0.55))
image dream_motes = SnowBlossom("dream_mote", count=36, border=40,
    xspeed=(-18, 18), yspeed=(-45, -15), start=4, fast=True)

transform dream_fade_in(t=2.0):
    alpha 0.0
    ease t alpha 1.0

# Fades from wherever it is now (no jump back to fully visible first).
transform dream_fade_out(t=2.0):
    ease t alpha 0.0


## Text: no box, soft glowing words in the lower third ########################

define dream = Character(None,
    window_background=None,
    window_yalign=0.86,
    what_xalign=0.5, what_text_align=0.5,
    what_xmaximum=620,
    what_size=24,
    what_color="#fff6ff",
    what_outlines=[(6, "#1a0b3326", 0, 0), (3, "#24104a66", 0, 0), (1, "#1a0b33cc", 0, 0)],
    what_slow_cps=22,
    ctc=None)
