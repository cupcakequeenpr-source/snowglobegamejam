label start:
    stop music
    scene black
    $ renpy.pause(4.0, hard=True)
    show text "{size=38}Episode X: Village Sweet Village{/size}" with dissolve
    $ renpy.pause(5.0, hard=True)
    hide text
    with dissolve
    $ renpy.pause(3.7, hard=True)
    scene bg snowyforest
    show text "The snow falls rapidly, it's in a rush to touch ground."
    show e scaredspeaking at right with moveinright
    e "W-Where am I?"
    show e scared at right
    zoom 1.5 //placeholder, will fix once the actual bg is in so it looks correct
    ease 2.0
    e "Huh... there's a foot path."
    "e decides to follow this mysterious foot path."
    jump villagescene

label villagescene:
    show bg mainvillagestreet
    show amelia speakingsmile at center with dissolve
    amelia "Oh hello you! I don't think I've ever seen you here before, you must be new!"
    show amelia smile at center
    show e confusedspeaking with fade
    e "What..Where exactly am I?"
    show amelia speakingsmile at center
    amelia "Why, you're in Sweet Village! My name's Amelia, whats yours? I don't think I've ever seen a new face here... well ever!"


    

    


label stayending:


label actending:


    return
