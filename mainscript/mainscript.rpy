label start:
    stop music
    scene black
    $ renpy.pause(4.0, hard=True)
    show text "{size=38}Episode X: Village Sweet Village{/size}" with dissolve
    $ renpy.pause(5.0, hard=True)
    hide text
    with dissolve
    $ renpy.pause(3.7, hard=True)
    e "Insert stuff here."
    e "Blah Blah Blah"
    return
