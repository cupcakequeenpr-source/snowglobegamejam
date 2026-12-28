transform intro_pan:
    align (0.0, 0.5)      
    pause 0.001             
    ease 40.7 align (1.0, 0.5)

transform text_blink:
    alpha 0.0
    linear 0.7 alpha 1.0
    pause 0.54
    linear 0.7 alpha 0.0
    repeat

screen intro_continue():

    modal True
    zorder 100

    text "» Advance":
        xalign 0.5
        yalign 0.85
        size 37
        color "#C5C5C5"
        at text_blink

    key "mouseup_1" action Return()
    key "mouseup_3" action Return()

    key "any_K_RETURN" action Return()

label splashscreen:
    play music config.main_menu_music fadein 2.0
    scene intseq at intro_pan
    show film at bln_add
    with dissolve
    $ renpy.pause(1.5, hard=True)
    show text "{size=38}Beyond the edge of what is known, past the boundaries of light and reason...{/size}" with dissolve
    $ renpy.pause(5.7, hard=True)
    hide text
    with dissolve
    $ renpy.pause(1.5, hard=True)
    show text "{size=38}...lies a place where our reality twists, where shadows breathe...{/size}" with dissolve
    $ renpy.pause(5.7, hard=True)
    hide text
    with dissolve
    $ renpy.pause(1.5, hard=True)
    show text "{size=38}...and where the impossible becomes inevitable, one way or another.{/size}" with dissolve
    $ renpy.pause(5.7, hard=True)
    hide text
    with dissolve
    $ renpy.pause(1.5, hard=True)
    show text "{size=38}We advise you watch your step, or you'll find yourself falling into...{/size}" with dissolve
    $ renpy.pause(5.7, hard=True)
    hide text
    with dissolve
    $ renpy.pause(1.5, hard=True)
    show drkzon:
        xalign 0.5
        yalign 0.5
        zoom 0.87
    with dissolve
    $ renpy.pause(3.0, hard=True)
    call screen intro_continue
    hide drkzon with dissolve
    $ renpy.pause(1.0, hard=True)
    hide screen intro_seq with dissolve
    return