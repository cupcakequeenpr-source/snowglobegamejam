### Characters

default bwfull = "Danger Sign"
default bwshort = "Danger Sign"
default bwcasual = "Danger"
default plfull = "Officer Phonograph"
default plshort = "Officer Graphy"
default plcasual = "Graphy"
default pcfull = "Penny Pencil"

label updt_chrnames:

    if persistent.name_style == "obj":
        $ bwfull = "Danger Sign"
        $ bwshort = "Danger Sign"
        $ bwcasual = "Signy"
    else:
        $ bwfull = "Berry Wornning"
        $ bwshort = "Berry"
        $ bwscasual = "Berry"

    if persistent.name_style == "obj":
        $ plfull = "Officer Phonograph"
        $ plshort = "Officer Graphy"
        $ plcasual = "Graphy"
    else:
        $ plfull = "Officer Vaara"
        $ plshort = "Officer Eino"
        $ plcasual = "Eino"

    return

define bw = Character("[bwshort]")
define pl = Character("Officer")
define pla = Character("[plshort]")
define vh = Character("Mayor")
define pc = Character("Waitress")

### BGs

image bg snowyforest = "images/backgrounds/forest.png"

### Other

image intseq = "images/introsequence.png"
image drkzon = "gui/title_solo.png"

image film = Movie(play="images/filmgrain.webm", size=(1440, 1080), loop=True)

transform bln_add:
    blend "add"
    alpha 0.25