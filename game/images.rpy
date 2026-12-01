image sprite jacksil = "sprites/jack/jack_silhouette_placeholder.jpg"



image bg city_street4_ni= "bgs/city_street4_ni.jpg"
image bg room_day = "bgs/room_bg_day.jpg"
image crowd = crowdgen("vfx/crowd1.png","vfx/crowd2.png","vfx/crowd3.png")


#titlecard
define flash = Fade(0.1, 0.0, 0.8, color="#fff")
image white = Solid("#fff")
image logo = "images/titlecard.png"

transform logo_intro:
    xalign 0.5 yalign 0.5
    zoom 0.85
    easein 4.0 zoom 1.0


transform night_tint:
    matrixcolor TintMatrix("#7d8cc4") * BrightnessMatrix(-0.2) * SaturationMatrix(0.7)

image bg room_night:
    "bg room_day"
    night_tint

