transform bg_dim:
    matrixcolor TintMatrix("#3e3e3e")

label stinger1:
    intr "And so, the little village continues its quiet existence, where its newest mailman faithfully delivers the correspondence of a community that has nowhere else to send it."
    intr "His former concerns regarding the whereabouts of the outside world have, in recent days, become matters of considerably less importance."
    intr "Perhaps somewhere beyond the limits of a world that has never known its own boundaries, there exists a much larger one."
    intr "[bwformal] however, has no particular interest in finding it anymore."
    intr "After all, why concern oneself with the things one cannot see, when everything one can see appears to be perfectly satisfactory?"
    intr "Perhaps that is the strangest thing our perception can think of."
    intr "For there are prisons built of iron, prisons built of stone, and prisons built of circumstances."
    intr "But the most accommodating prison of all... "
    extend "is the one that convinces its prisoner, he {i}is{/i} home."
    intr "And for [bwformal], a man who once made his living by finding people's addresses..."
    intr "Now resides at an address from which there is no departure."
    intr "A resident of a very small world."
    intr "And a permanent fixture..."
    intr "{w=2.0}{i}{b}...in the Dark Zone.{/i}{/b}"
    $ renpy.pause(4.7, hard=True)
    show text "{size=80}Ending A: Lumikylä{/size}" with dissolve
    $ renpy.pause(5.0, hard=True)
    hide text
    with dissolve
    $ renpy.pause(4.7, hard=True)
    jump closing

    ## Stinger monologue for stay ending

label stinger2:
    intr "There is an old saying that the grass is always greener on the other side."
    intr "A comforting little notion that somewhere beyond our presence lies something better, something greater, and something worth the trouble of finding."
    intr "But what happens when there is no other side?"
    intr "What happens when the horizon is merely an illusion, with the impossibility of arriving anywhere else?"
    intr "For [bwformal], he was a man who wanted nothing more than to leave a place he did not understand, filled with the company of people who knew nothing of sorrow or dissatisfaction."
    intr "A man who rejected a home, a livelihood, and a sense of belonging for a promise that does not exist."
    intr "{w=2.0}And perhaps that is the most cruelest prison of them all."
    intr "Not one of iron bars or stone walls, but one that gives you everything you could possibly want."
    intr "Save for the freedom to discover whether there is anything beyond the little village [bwformal] has searched for."
    intr "And now, at last, it has come to an end."
    intr "And there remains a community inside that knows nothing of its own boundaries."
    intr "A place that will go on without ever seeing the bigger outside world, with a man who knows there should be one."
    intr "It's a village without an elsewhere."
    intr "A village behind glass."
    intr "A village..."
    intr "{w=2.0}{i}{b}...in the Dark Zone.{/i}{/b}"
    $ renpy.pause(4.7, hard=True)
    show text "{size=80}Ending A: Snowglobe{/size}" with dissolve
    $ renpy.pause(5.0, hard=True)
    hide text
    with dissolve
    $ renpy.pause(4.7, hard=True)
    jump closing

    ## Stinger monologue for act ending

label closing:
    $ quick_menu = False
    play music config.main_menu_music fadein 1.9
    scene bg snowyforest at bg_dim
    show film at bln_add
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=103}The Dark Zone{/size}\n\n{size=40}Created by{/size}\n\n{size=65}Team Cup Of Snow{/size}" with dissolve
    $ renpy.pause(1.8, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=40}Inspired by{/size}\n\n{size=103}The Twilight Zone{/size}\n\n{size=28}by{/size}\n{size=65}Rod Serling{/size}" with dissolve
    $ renpy.pause(1.8, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=40}Made for{/size}\n\n{size=78}DeadStray Studios - Winter 2026(7) Jam{/size}" with dissolve
    $ renpy.pause(1.8, hard=True)
    hide text
    with dissolve
    $ renpy.pause(1.2, hard=True)
    show text "{size=103}\"Village Sweet Village\"{/size}" with dissolve
    $ renpy.pause(1.3, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=40}With{/size}\n\n{size=103}[bwfull]\n[plfull]\n[vhfull]{/size}\n\n{size=65}And additional characters{/size}" with dissolve
    $ renpy.pause(1.3, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=40}Written by{/size}\n\n{size=103}cuppy\nIcey{/size}" with dissolve
    $ renpy.pause(1.3, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=40}Programming by{/size}\n\n{size=103}cuppy\nIcey{/size}" with dissolve
    $ renpy.pause(1.3, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=40}Art & Backgrounds by{/size}\n\n{size=103}Icey{/size}" with dissolve
    $ renpy.pause(1.3, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=40}UI Design by{/size}\n\n{size=103}cuppy\nIcey{/size}" with dissolve
    $ renpy.pause(1.3, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=40}Music & Assets from{/size}\n\n{size=103}Pixabay{/size}" with dissolve
    $ renpy.pause(1.3, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=40}Vintage Effects from{/size}\n\n{size=103}YouTube{/size}" with dissolve
    $ renpy.pause(1.3, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=40}Sound Design by{/size}\n\n{size=103}Icey{/size}" with dissolve
    $ renpy.pause(1.3, hard=True)
    hide text
    with dissolve
    $ renpy.pause(1.0, hard=True)
    show text "{size=40}Special Thanks to{/size}\n\n{size=103}DeadStray Studios\nThe Twilight Zone\nRen'Py\nBFDI\nour friends and supporters{/size}\n\n{size=65}...and you, for playing{/size}" with dissolve
    $ renpy.pause(5.3, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.3, hard=True)
    show text "{size=40}Made with{/size}\n\n{size=103}Ren'Py\nPython{/size}" with dissolve
    $ renpy.pause(2.0, hard=True)
    hide text
    with dissolve
    $ renpy.pause(2.0, hard=True)
    show text "{size=103}See you next time! <3{/size}" with dissolve
    $ renpy.pause(7.2, hard=True)
    hide text
    with dissolve
    $ renpy.pause(0.2, hard=True)
    stop music fadeout 2.7
    scene bg black
    show film at bln_add
    with dissolve
    $ renpy.pause(5.1, hard=True)
    show text "{size=103}The Dark Zone{/size}\n\n{size=40}Created by Team Cup Of Snow{/size}\n\n{size=28}in association with{/size}\n{size=65}DeadStray Studios - Winter 2026(7) Jam{/size}" with dissolve
    $ renpy.pause(8.8, hard=True)
    hide text
    with dissolve
    $ renpy.pause(5.2, hard=True)
    $ quick_menu = True
    return

    ## Closing credits
    