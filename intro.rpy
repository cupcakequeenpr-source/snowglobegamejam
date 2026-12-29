init python:
    import math
    def intrpn(trans, st, at):
        duration = 40.7
        fps = 24.0
        delay = 0.001
        if st < delay:
            trans.align = (0.0, 0.5)
            return 0.0
        elapsed = st - delay
        if elapsed >= duration:
            trans.align = (1.0, 0.5)
            return None
        step = 1.0 / fps
        quantized_time = math.floor(elapsed / step) * step
        progress = quantized_time / duration
        eased = 0.5 - 0.5 * math.cos(math.pi * progress)
        trans.align = (eased, 0.5)
        return step / 2.0 

init python:
    import math
    def stepped_alpha_func(trans, st, at, duration=1.0, fps=24.0, start_alpha=0.0, end_alpha=1.0):
        if st >= duration:
            trans.alpha = end_alpha
            return None
        step = 1.0 / fps
        quantized_time = math.floor(st / step) * step
        progress = quantized_time / duration
        trans.alpha = start_alpha + (end_alpha - start_alpha) * progress
        return step / 2.0

transform fadein24(duration=1.0):
    alpha 0.0
    function renpy.curry(stepped_alpha_func)(duration=duration, fps=24.0, start_alpha=0.0, end_alpha=1.0)

transform fadeout24(duration=1.0):
    alpha 1.0
    function renpy.curry(stepped_alpha_func)(duration=duration, fps=24.0, start_alpha=1.0, end_alpha=0.0)

transform intro_pan:
    align (0.0, 0.5)
    function intrpn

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
    play noise "audio/static.ogg" loop if_changed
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
    show drkzon at fadein24(2.0):
        xalign 0.5
        yalign 0.5
        zoom 0.87
    with dissolve
    $ renpy.pause(3.0, hard=True)
    call screen intro_continue
    show drkzon at fadeout24(1.5)
    pause 1.5
    hide drkzon
    $ renpy.pause(1.0, hard=True)
    hide screen intro_seq with dissolve
    return