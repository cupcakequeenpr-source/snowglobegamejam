default attitude = 0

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
    show e confusedspeaking with fade at left
    e "What..Where exactly am I?"
    show e confused 
    show amelia speakingsmile at center
    amelia "Why, you're in Sweet Village! My name's Amelia, whats yours? I don't think I've ever seen a new face here... well ever!"
    show amelia smile at center

    menu:
        "Get me out of here NOW. Whatever you are."
            $ attitude -= 1
            //attitude will affect certain dialogue from npcs, nicer = more likely to believe/trust protag and kinder dialogue, neg attitude is opposite
            show e angryspeaking at left
            e "I'm e. I seriously don't want to be here, just show me your nearest airport please."
            show e angry at left
            show amelia shockspeaking
            amelia "Thats not very kind of you! But okay... I can take you to city hall for now, maybe the mayor can temper your worries. I'm sure you'll love it here in due time!"
            show amelia nervous
            jump cityhallscene

        "How can I get home, can you help me?"
            $ attitude += 1
            show e confusedspeaking at left
            e "I'm e..Where exactly is Sweet Village? How can I get home to Peru?"
            show e confused
            show amelia shockspeaking at center
            amelia "You're a long way from Peru... We're in Finland! Here, let me bring you to the city hall, maybe the mayor can help you get settled!"
            show amelia shock at center
            show e confusedspeaking at left
            e "Alright..."
            jump cityhallscene

label cityhallscene:
    //mayor yap, questioning mayor and the locals, after that jumps to village bg scene again (or in front of a shop showing potential job if they stay)

label shoporvillagebgscene:
//here just some chatter before they take protag to new home

label newhomescene:
//as they get ready for bed or wakeup, big choice occurs; stay or act
   

label stayending:


label actending:


    return
