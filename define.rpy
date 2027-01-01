init python:
    renpy.music.register_channel(name='typwr', mixer='voice', loop=True)

    def Type(event, interact=True, **kwargs):
        if not interact:
            return

        if event == "show":
            renpy.sound.play("audio/typewriter.ogg", loop=True, channel="typwr")
        elif event in ("slow_done", "end"):
            renpy.sound.stop(channel="typwr")

    config.character_callback = Type

### Characters

default bwfull = "Danger Sign"
default bwshort = "Danger"
default bwformal = "Mr. Danger Sign"
default plfull = "Officer Phonograph"
default plshort = "Officer Graphy"
default plcasual = "Graphy"
default vhfull = "Mayor Bell"

label updt_chrnames:

    if persistent.name_style == "obj":
        $ bwfull = "Danger Sign"
        $ bwshort = "Danger"
        $ bwformal = "Mr. Danger Sign"
    else:
        $ bwfull = "Berry Wornning"
        $ bwshort = "Berry"
        $ bwformal = "Mr. Wornning"

    if persistent.name_style == "obj":
        $ plfull = "Officer Phonograph"
        $ plshort = "Officer Graphy"
        $ plcasual = "Graphy"
    else:
        $ plfull = "Officer Vaara"
        $ plshort = "Officer Eino"
        $ plcasual = "Eino"

    if persistent.name_style == "obj":
        $ vhfull = "Mayor Bell"
    else:
        $ vhfull = "Mayor Valinen"

    return

define bw = Character("[bwfull]")
define pl = Character("Officer")
define pla = Character("[plshort]")
define vh = Character("[vhfull]")
define pc = Character("Girl")
define pw = Character("Postal Worker")
define intr = Character(
    None,
    window_background=None,
    window_xalign=0.5,
    window_yalign=0.5,
    what_xalign=0.5,
    what_text_align=0.5,
)

### Sprites

image pl neutral = "images/eino/pl_neutral.png"
image pl smile = "images/eino/pl_smile.png"
image pl boast = "images/eino/pl_boast.png"

image vh neutral = "images/lumi/vh_neutral.png"
image vh smile = "images/lumi/vh_smile.png"
image vh boast = "images/lumi/vh_boast.png"
image vh lean = "images/lumi/vh_lean.png"

### BGs

image bg black = "images/bg_black.png"
image bg snowyforest = "images/backgrounds/forest.png"
image bg sky = "images/backgrounds/sky.png"
image bg mainstreet = "images/backgrounds/village.png"
image bg mayrhall = "images/backgrounds/office.png"
image bg postoffice = "images/backgrounds/postoffice.png"
image bg flatlands = "images/backgrounds/flatlands.png"

### CGs
image cg bw = "images/cg/cg_bw.png"

### Other

image intseq = "images/introsequence.png"
image drkzon = "gui/title_solo.png"

image film = Movie(play="images/filmgrain.webm", size=(1440, 1080), loop=True)

transform bln_add:
    blend "add"
    alpha 0.25

transform cgzoomout(duration=15.0):
    fps 24
    subpixel True
    anchor (0.5, 0.5)
    align (0.5, 0.5)
    zoom (1534.0 / 1440.0)
    ease duration zoom 1.0