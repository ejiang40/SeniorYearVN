## Snow ########################################################################
##
## A custom particle system, layered over the city street so the snow feels
## like part of the place, not a sticker on top of it:
##
##   - three depth layers (far specks, mid flakes, near out-of-focus bokeh),
##     each falling, swaying and blowing at its own parallax speed
##   - flakes that pass under a streetlight light up warm
##   - wind and density are live: set `snow_wind` / `snow_density` and every
##     layer eases toward the new values (gusts, lulls, a blizzard)
##   - light cones under the lamps, ground snow that builds up over time,
##     drifting mist, and frost creeping in on the lens
##
##   show snow_city              # the whole composed street
##   $ snow_target(wind=1.5, density=1.0)

default snow_wind = 0.15      # -2 (hard left) .. 2 (hard right)
default snow_density = 0.35   # 0 .. 1

init python:
    import random as _snow_random
    import math as _snow_math

    # Streetlights in city_street4_ni (x, y, radius, warm?) in screen pixels.
    SNOW_LAMPS = [
        (260, 136, 95, True), (127, 197, 70, True), (220, 240, 60, True),
        (445, 212, 75, False), (545, 220, 60, True), (435, 272, 45, True),
        (703, 418, 55, True),
    ]

    def snow_target(wind=None, density=None):
        if wind is not None:
            store.snow_wind = wind
        if density is not None:
            store.snow_density = density

    class Snowfall(renpy.Displayable):
        """One depth layer of snow.

        depth: 0 (far) .. 1 (near). Nearer flakes are bigger, fall faster,
        react more to wind and sway further (parallax)."""

        def __init__(self, images, count, depth, speed, sway, alpha=1.0,
                     lit=True, seed=0, **kwargs):
            super(Snowfall, self).__init__(**kwargs)
            self.images = [renpy.displayable(i) for i in images]
            self.lit_images = [Transform(i, matrixcolor=TintMatrix("#ffd7a0") * BrightnessMatrix(0.15))
                               for i in self.images]
            self.green_images = [Transform(i, matrixcolor=TintMatrix("#a8ffe0"))
                                 for i in self.images]
            self.count = count
            self.depth = depth
            self.speed = speed
            self.sway = sway
            self.alpha = alpha
            self.lit = lit
            self.seed = seed
            self.parts = None
            self.last_st = None
            self.wind = None
            self.density = None

        def _spawn(self, w, h):
            rnd = _snow_random.Random(self.seed)
            self.parts = []
            for i in range(self.count):
                self.parts.append([
                    rnd.uniform(-60, w + 60),            # x
                    rnd.uniform(-40, h),                 # y
                    rnd.uniform(0.75, 1.3),              # speed scale
                    rnd.uniform(0, 6.283),               # sway phase
                    rnd.uniform(0.6, 1.6),               # sway frequency
                    rnd.randrange(len(self.images)),     # image
                    rnd.random(),                        # spawn order (for density)
                ])

        def render(self, width, height, st, at):
            w, h = config.screen_width, config.screen_height
            if self.parts is None:
                self._spawn(w, h)

            dt = 0.0 if self.last_st is None else max(0.0, min(st - self.last_st, 0.1))
            self.last_st = st

            # Ease toward the scene's current wind and density.
            k = 1.0 - _snow_math.exp(-dt * 0.8)
            if self.wind is None:
                self.wind, self.density = store.snow_wind, store.snow_density
            self.wind += (store.snow_wind - self.wind) * k
            self.density += (store.snow_density - self.density) * k

            wind_px = self.wind * (40 + 160 * self.depth)
            rv = renpy.Render(w, h)
            imgs = [renpy.render(i, w, h, st, at) for i in self.images]
            lits = [renpy.render(i, w, h, st, at) for i in self.lit_images] if self.lit else None
            greens = [renpy.render(i, w, h, st, at) for i in self.green_images] if self.lit else None

            for p in self.parts:
                vy = self.speed * p[2] * (1.0 + 0.35 * abs(self.wind))
                p[1] += vy * dt
                p[0] += (wind_px * p[2] + _snow_math.cos(st * p[4] + p[3]) * self.sway) * dt

                if p[1] > h + 30:
                    p[1] = -30
                    p[0] = _snow_random.uniform(-80, w + 80) - wind_px * 0.6
                if p[0] < -90:
                    p[0] += w + 180
                elif p[0] > w + 90:
                    p[0] -= w + 180

                # Density: only the first share of flakes (by spawn order) show.
                if p[6] > self.density:
                    continue

                x = p[0] + _snow_math.sin(st * p[4] * 1.7 + p[3]) * self.sway * 0.25
                y = p[1]
                src = imgs[p[5]]

                if self.lit:
                    for lx, ly, lr, warm in SNOW_LAMPS:
                        # Light falls in a cone below each lamp.
                        dx = (x - lx) / (lr + max(0, y - ly) * 0.6)
                        dy = (y - ly) / (lr * 2.2)
                        if y > ly - lr * 0.5 and dx * dx + dy * dy < 1.0:
                            src = (lits if warm else greens)[p[5]]
                            break

                sw, sh = src.get_size()
                rv.blit(src, (int(x - sw / 2), int(y - sh / 2)))

            if self.alpha < 1.0:
                rv.alpha = self.alpha
            renpy.redraw(self, 0)
            return rv


image snow_far = Snowfall(["vfx/snow/flake_s.png"], 260, 0.0, 38, 10, alpha=0.75, seed=1)
image snow_mid = Snowfall(["vfx/snow/flake_s.png", "vfx/snow/flake_m.png"], 170, 0.5, 70, 22, seed=2)
image snow_near = Snowfall(["vfx/snow/flake_l.png", "vfx/snow/bokeh.png"], 18, 1.0, 140, 40, alpha=0.5, lit=False, seed=3)


## The composed street ########################################################

# Night street, graded colder and a touch darker for snow.
transform snow_grade:
    matrixcolor SaturationMatrix(0.75) * TintMatrix("#c9d6ff") * BrightnessMatrix(-0.04)

# Very slow push-in, so the street feels alive behind the snow.
transform snow_drift_cam:
    anchor (0.5, 0.5) pos (0.5, 0.5)
    zoom 1.0
    ease 60.0 zoom 1.06 xoffset -12
    ease 60.0 zoom 1.0 xoffset 0
    repeat

transform snow_cone(x, y, w=1.0, a=0.55):
    anchor (0.5, 0.0) pos (x, y) zoom w blend "add" alpha a
    block:
        ease 2.3 alpha a * 0.8
        ease 1.9 alpha a
        repeat

transform snow_halo(x, y, z=0.35, a=0.6):
    anchor (0.5, 0.5) pos (x, y) zoom z blend "add" alpha a
    block:
        ease 3.0 alpha a * 0.75 zoom z * 1.05
        ease 3.0 alpha a zoom z
        repeat

# Ground snow builds up over `t` seconds.
transform snow_build(t=90.0, a=1.0):
    alpha 0.0
    linear t alpha a

transform snow_mist_pan:
    ypos 410 xpos 0 alpha 0.9
    linear 40.0 xpos -800
    xpos 0
    repeat

transform snow_frost_creep(t=60.0, a=0.9):
    alpha 0.0
    ease t alpha a

image snow_street = Fixed(
    At("bg city_street4_ni", snow_grade),
    At("vfx/snow/cover.png", snow_build(120.0, 0.95)),
    At("vfx/snow/cone.png", snow_cone(260, 140, 1.0, 0.45)),
    At("vfx/snow/cone.png", snow_cone(127, 200, 0.7, 0.35)),
    At("vfx/snow/cone.png", snow_cone(545, 224, 0.65, 0.3)),
    At("vfx/glow_soft.png", snow_halo(260, 136, 0.4, 0.55)),
    At("vfx/glow_soft.png", snow_halo(127, 197, 0.28, 0.45)),
    At("vfx/glow_soft.png", snow_halo(545, 220, 0.25, 0.4)),
    xysize=(800, 600))

image snow_city = Fixed(
    At("snow_street", snow_drift_cam),
    "snow_far",
    "snow_mid",
    At("vfx/snow/mist.png", snow_mist_pan),
    "snow_near",
    At("vfx/snow/frost.png", snow_frost_creep(90.0, 0.85)),
    At("vfx/vignette.png", Transform(alpha=0.55)),
    xysize=(800, 600))
