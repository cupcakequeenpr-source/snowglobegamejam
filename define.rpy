### Characters

define e = Character("Eileen")

### BGs

### Other

image intseq = "images/introsequence.png"
image drkzon = "gui/title_solo.png"

image film = Movie(play="images/filmgrain.webm", size=(1440, 1080), loop=True)

transform bln_add:
    blend "add"
    alpha 0.25