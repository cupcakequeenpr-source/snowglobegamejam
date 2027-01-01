default attitude = 0

label start:
    window hide
    $ renpy.music.set_volume(0.34, channel='typwr')
    $ renpy.music.play("audio/static.ogg", channel="noise", loop=True, if_changed=True)
    stop music
    scene bg black
    show film at bln_add
    $ renpy.pause(2.4, hard=True)
    if not persistent.namsty_chs:
        call screen namestyle with dissolve
        call updt_chrnames
    $ renpy.pause(4.0, hard=True)
    show text "{size=80}Episode X: Village Sweet Village{/size}" with dissolve
    $ renpy.pause(5.0, hard=True)
    hide text
    with dissolve
    $ renpy.pause(3.7, hard=True)
    intr "Consider, if you will, a man whose profession is to carry messages from one place to another."
    intr "A man acquainted with the comforting notion that somewhere, at the end of every journey, there is a place to arrive."
    intr "His name is [bwfull]."
    intr "A mailman by trade, and a stranger by circumstance."
    intr "And, at present, a rather unfortunate guest of a place that appears to have no particular interest in letting him go."
    intr "For [bwformal], the answer will soon become apparent."
    intr "With no memory of the crossing, and no map for the thaw, only the quiet pull of something tucked inside the pines is what awaits."
    intr "Where the stoves never cool and nobody ever packs a bag."
    intr "A simple enough predicament, perhaps. "
    extend "But then again, simple predicaments have a peculiar habit of becoming anything but."
    window hide
    pause 2.0
    play sound "audio/forest.ogg" volume 0.18 fadein 1.0 loop
    scene cg bw at cgzoomout(duration=15.0)
    show film at bln_add
    with dissolve
    pause 1.5
    window show
    "My senses picked up a faint, distant howl of the wind with an almost low, imperceptible rumbling that my body could hear."
    "The floor was fluffy, but cold. "
    extend "Very cold."
    "Far from comparable with what my time down south has experienced in my lifetime."
    "If one were to exclude the sounds of rustling leaves around where I felt I was, it is as if I was stuck within the vacuum of space."
    "Frightening, but fascinating."
    "Fortunately, I did not need to continue imagining sensory feelings, as I began shifting."
    bw "Ugh."
    bw "Good heavens, has the neighbor opened my window again, or..."
    "Gradually the picture faded in, even if it was all blurry."
    window hide
    pause 0.7
    scene bg snowyforest
    show film at bln_add
    with dissolve
    pause 1.5
    window show
    "White sheets of landscape filled my sight, interrupted by dark vertical silhouettes standing proudly into the sky."
    bw "Goddamnit..."
    "Attempting to sit up, I press against the soft ground, attempting to lift myself onto my feet."
    "It was freezing. "
    extend "Uncomfortably so."
    bw "It can't be..."
    "With its white texture and temperature, nothing else could have possibly sank into my mind."
    "{i}Snow.{/i}"
    bw "Snow? But it never snows here in..."
    bw "Wait a darn minute, where in the world am I? What kind of joke is this?"
    "I took in my surroundings while regaining my balance."
    "The surrounding trees were tall and dense, with branches covered in thick layers of snow, while the pale morning sky can be seen through the canopy."
    "There was no immediate sign of civilization."
    bw "Well this is certainly a fine mess."
    bw "I've founded myself in a snow-covered forest in god-knows-where, all alone."
    bw "..."
    bw "I know I wished for peace and quiet, but this is rattling my cage."
    "I looked down at myself."
    "My scarf was slightly disheveled, but otherwise intact. My leather bag is dusty, my hat has dampened, and there were traces of snow along my body."
    play audio "audio/shake.ogg" volume 1.6
    "I opened my bag, and still carried my essentials too. "
    extend "Wallet, keys, random envelopes, and a handkerchief."
    bw "Wonderful, at least I'm in one piece."
    "My feet stumbled around the snow, trying to get used to the soft ground my feet are constantly plowing through."
    bw "I was walking home, wasn't I?"
    bw "I remember my bicycle, a dark alley, some music..."
    bw "Oh I hope I haven't traveled the whole country and into Canada by chance."
    "It wasn't out of the picture, but my head is spinning just seeing if anything's still pumping in my mind."
    "It's all fragments I cannot put together."
    "I {i}know{/i} I was going somewhere. I {i}know{/i} I was doing something."
    "But it is as if someone took a pair of scissors to my recollection and left me with nothing but scraps."
    "How terribly inconvenient."
    "I exhaled, forming a small cloud of cool air."
    bw "I believe it is smartest if I conserve my energy."
    bw "I'm afraid I lack anything to know exactly where I am. All I see is snow and trees, which is no good."
    bw "I should find a telephone. A local authority. Anyone."
    "And perhaps somewhere with a bit of warmth on the side."
    "..."
    bw "Huh, a foot path."
    "My eyes locked towards a narrow path through the forest, which felt too paved to simply be natural."
    "Even fences lined each side, and no inanimate tree would dare chopping itself down to decorate it."
    bw "Appears rather mysterious."
    bw "But I'll take all of the chances I get."
    play audio "audio/snowsteps.ogg" volume 1.7
    stop sound fadeout 1.6
    scene bg sky
    show film at bln_add
    with dissolve
    "So slowly and steadily, I trudged through the deep snow and followed this peculiar route through the trees."
    "The adventure itself came short of exhilirating. "
    extend "The forest was strangely quiet, save for the occasional rustle of branches."
    "The sky as well looked odd, or maybe it's my paranoia kicking in."
    bw "I'm starting to get the impression that I did end up in Canada."
    bw "Or Michigan."
    "I kept on conversing with myself, ignoring my own heeds."
    "Eventually with the forest behind me, I saw faint golden lights in the distance, enough to make me stop and stare in excitement."
    bw "Is that, a settlement?"
    "Unless it's a bunch of fireflies, it sure appeared as one."
    bw "Yes! Civilization!"
    bw "Oh thank heavens, I'm not in the middle of nowhere after all."
    "Adjusting my hat and bag, I doubled my speed over to the town situated in the middle of flat terrain, seeing it grow closer."
    jump village

label village:
    window hide
    pause 0.7
    play audio "audio/snowsteps.ogg" volume 1.7
    play sound "audio/children.ogg" volume 0.5 fadein 1.4 loop
    play music "music/villagesong.ogg" volume 0.4 fadein 1.4 loop
    scene bg mainstreet
    show film at bln_add
    with dissolve
    pause 1.7
    window show
    "As snowfall began falling rapidly onto the fluffy ground, what opened beyond my eyes was nothing like the city I've spent my whole lifetime in."
    "It was a picturesque town full of color, where shops and houses lined the streets, and decorative garlands hung between them."
    "Small lanterns illuminated the walkways, and colorful ribbons have been tied around the lampposts, giving it a very festive vibe for the month."
    "Several residents walked through the square, carrying baskets and greeting one another."
    "A group of children were playing in the snow nearby."
    "Somewhere in the distance too, a cheerful melody livened up the town through loudspeakers. "
    extend "Despite the lack of any thereof."
    "This place seems unusually joyful for such a cold morning."
    bw "Goodness, they've certainly gone to some trouble with the decorations."
    bw "Ribbons, lanterns, wreaths..."
    bw "I would live here if I could, but I must focus on the bigger issue first."
    show pl neutral:
        xalign 0.5
        yalign 1.0
    with dissolve
    "I approached an object standing nearby, and turns out, he was a police officer."
    "He wore a police hat with a thick belt of gear and an ID, and was standing there, observing the morning activities."
    bw "Excuse me, officer, sir?"
    hide pl neutral
    show pl smile:
        xalign 0.5
        yalign 1.0
    "Seeing me, he already had a welcoming smile on him."
    pl "Fine morning mister, I don't think I've ever seen you here before, you must be new!"
    bw "Well, I suppose that's putting it mildly."
    "Do I really look that foreign? Wow."
    bw "If I may trouble you, mind you tell me where exactly I am?"
    hide pl smile
    show pl boast:
        xalign 0.5
        yalign 1.0
    pl "Why, you're in Lumikylä of course! The most pleasant village you never want to leave!"
    bw "Lumi what now?"
    hide pl boast
    show pl smile:
        xalign 0.5
        yalign 1.0
    pl "Lumikylä! It's Finnish for \"Snow Village\". Are you implying you do not know it?"
    bw "I don't even know what \"Finnish\" is. Are we anywhere in America?"
    "He chuckled, clearly amused."
    pl "Well it matters less than you think. So tell me, what brings you here? I don't think I've ever seen a new face here... well ever!"
    "When I traversed here, I assumed I would be the nosy one. "
    extend "Perhaps I'm wrong."
    window hide
    menu:
        "Be agitated.":
            $ attitude -= 1
            window show
            bw "I'm afraid it is none of your business."
            bw "Just tell me how I can leave this goddamn town, village, whatnot of yours!"
            hide pl smile
            show pl neutral:
                xalign 0.5
                yalign 1.0
            "Instantly I regretted my words, since I forgot he's a police officer."
            show screen popup("The officer did not appreciate that.")
            "But surprisingly, he only bore a frown. Not a disappointed frown either."
            pl "That's not very civilized of you, mister!"
            "I rolled my eyes and crossed my arms. "
            extend "I was getting sort of impatient."
            pl "But okay... I can assist you to city hall for now. Maybe the mayor can temper your worries!"
            hide pl neutral
            show pl boast:
                xalign 0.5
                yalign 1.0
            pl "We do advise you stay. We're sure this community can satisfy you someway in due time!"
            bw "Great, lead the way then, sir."
            play audio "audio/snowsteps.ogg" volume 1.7
            hide pl smile
            scene bg sky
            show film at bln_add
            with dissolve
            "After the tension has subsided, the police officer personally led me through the lit streets, passing by locals handling their day-to-day routines."
            jump mayrhall

        "Stay composed.":
            $ attitude += 1
            window show
            bw "I don't know. All I recall was going home, fainting, and waking up in a forest near here."
            bw "I really wish to go home. I have a career, and a family to return to..."
            show screen popup("The officer appreciated your honesty.")
            "He bit his lip, formulating something in his mind before responding swiftly."
            hide pl smile
            show pl neutral:
                xalign 0.5
                yalign 1.0
            pl "Oh dear, I apologize for your circumstances."
            hide pl neutral
            show pl boast:
                xalign 0.5
                yalign 1.0
            pl "Perhaps if you let me assist you to the city hall, maybe the mayor can help you get settled!"
            pl "You can rest up, take the scenery in, and we'll figure the rest out soon!"
            bw "Alright then, sir..."
            play audio "audio/snowsteps.ogg" volume 1.7
            scene bg sky
            show film at bln_add
            with dissolve
            "After a short reassurance in the middle of the square, the police officer made sure to stick to the route to townhall while I stuck behind."
            "Sure is a way for a better look into the people I might manage with soon."
            jump mayrhall

# No sprites for protag because first person. Add the sprites in for the police officer later

label mayrhall:
    "And it's as if everywhere I go, it was bustling like a fish market. "
    extend "Except fish markets are grimier than this."
    pl "Oh, I almost forgot! I allow you to call me [plfull], or just [plcasual]."
    pla "What about you?"
    bw "[bwfull]."
    pla "A very sweet name your parents gave!"
    bw "I believe my parents are none of your concern."
    window hide
    pause 0.7
    stop sound fadeout 1.4
    stop music fadeout 1.4
    scene bg mayrhall
    show film at bln_add
    with dissolve
    pause 1.7
    window show
    "After a few minutes, me and [plshort] were already standing by the municipal office, with the mayor herself by the desk."
    "It feels weird standing in such a bureaucratic place only minutes after entering. "
    extend "It's as if I've done a heinous crime."
    "The mayor shifted to look at us two, and like [plfull], gave me a big upbeat grin."
    vh "Oh why hello there! Mind telling who our fine visitor here is?"
    "Is it my appearance? It must be my appearance..."
    bw "Good day [vhfull], if I am correct. I'm [bwfull], and I woke up in a forest nearby and found your settlement here."
    bw "Is there a bus station here, or a train station? Any service out of town?"
    "The mayor furrowed her brow, mixing it with a concerned expression, almost as if what I asked was incomprehensible."
    vh "Our village hasn't had road access for years, and it's hard recalling any bus or train coming through here."
    vh "Why the bizarre question anyway? I can't fathom anyone wanting to once they're settled in."
    "She warmly gestures towards a chair I can sit on."
    bw "Well I apologize Ms. Mayor, but you must be mistaken."
    bw "I have a family, and a home someplace else."
    bw "I have an entire city I want to return to, where everything I've ever done is still there. "
    extend "It doesn't even snow there!"
    bw "So please, I want to go back."
    vh "I understand your predicament [bwformal], but without service, it may take some time."
    vh "In the meantime, we can arrange you a place to stay. "
    extend "And if you're looking for work, we {i}do{/i} have open applications for another mailman."
    "Wait, free housing and my job back? That's absurdly convenient."
    vh "Besides, you might find it undoubtedly pleasing here with the friendly people in the community."
    "Keeping a sweet smile, she leaned in intentionally."
    vh "Trust us. "
    extend "We don't know what's out there, so it's for your own safety."
    vh "Lumikylä is {i}wonderful{/i}. It's a charming place, if I say so myself."
    vh "But let's not get carried away with boasting."
    "A chuckle escaped her throat, while [plshort] giggled alongside. "
    extend "I was close to forgetting he was still in our room."
    menu:
        "Question the mayor.":
            $ attitude -= 1
            bw "I have a slight suspicion you're imprisoning me in this village you govern."
            bw "And sorry, but I'm not too keen in staying in a borderline Christmas postcard with citizens forced into happiness."
            bw "I admire the decorations, but you'll have to take someone's life if it means me staying."
            show screen popup("She does not seem to appreciate your lack of trust.")
            "The mayor sighs, looking down at the floor in disappointment."
            vh "I-I assure you, [bwformal], I do not intend to irritate anyone."
            vh "We all have free will, and I just want to help new faces into fitting in while we figure everything else out."
            "She genuinely appears concerned for my well-being."
            "Am I the crazy one? It can't be..."
            if attitude < 0:
                pla "Please [bwshort], calm your nerves down. "
                pla "[vhfull] only wants to help. Don't be a wet rag on her."
                bw "Do {i}not{/i} \"[bwshort]\" me, officer."
                "Nothing else but a shallow exhale came out him."
            vh "In the meantime, I think you should take a look around while we arrange your housing in an hour or less."
            bw "Well, as if I have a choice."
            jump village2

        "Ask about the town.":
            $ attitude += 1
            bw "If you say so, then what can you share me about, you know."
            show screen popup("She seems to be fond of your interest.")
            vh "Lumikylä? Well I'm thrilled!"
            "That sure made her start talking."
            vh "It's a small village between forests, plains, and hills, but we have a strong sense of community."
            vh "There are a lot of local businesses to satisfy oneself until the next century, and we support each other like family as much as possible."
            vh "Mind I also share the upcoming Christmas party our whole village will be holding this week?"
            vh "It's why I'm honored to be represented as the mayor here. "
            extend "It brings me pride and joy, staying somewhere I'm most familiar in."
            "Was I just forcefed a tourism advertisement about it? "
            extend "I can't guess whether it really persuaded me, but..."
            bw "I see."
            vh "Oh! It's best if you head outside and get comfortable with the sights while we take care of your quarters."
            bw "As you wish, Mayor."
            jump village2

        "Stay silent.":
            "I didn't bother with humoring the mayor any further, so I simply surveyed her area."
            "For a small town in the middle of nowhere, it was adorned with various awards and certificates, and several framed photographs of her with different locals."
            "She really is gratified of her town."
            "Not as institutional as my mind says otherwise. "
            extend "It's closer to 'homey.'"
            vh "[bwformal]? Is there any trouble?"
            bw "Oh don't fret. I was just admiring the office you've decorated."
            vh "I'm delighted you noticed!"
            vh "I sure am proud of my town and the work we do here. "
            extend "We have a great community, and I'm always looking for ways to improve it."
            vh "For example, a new mailman."
            "I groaned at the last word."
            bw "Mind I exit your hall now, [vhfull]?"
            vh "Yes you may, [bwfull]. "
            extend "And as friendly advice, you should check out our local businesses while we prepare your accommodation."
            vh "You might be here for a while."
            "I shook my head, reaching for the door handles behind me as swiftly as my arms allowed it."
            jump village2

label village2:
    "Without further assistance, I took my own autonomy to leave both of them behind, and head out into the town square to take in the sights and sounds of..."
    "However you pronounce the name again."
    "I need to get away from authority for a bit..."
    play sound "audio/children.ogg" volume 0.5 fadein 1.4 loop
    play music "music/villagesong.ogg" volume 0.4 fadein 1.4 loop
    scene bg sky
    show film at bln_add
    with dissolve
    "I take in the busy streets of the snowy wonderland, as people went with their daily lives."
    "The music kept blasting, the children kept playing, and the rest of the women and gentlemen kept their stride, with not a single frown on sight."
    "This village really is alive, almost perfectly catered, and I can't help but feel something about it."
    "Will I ever find my way out?"
    "..."
    "I stand on the side of the street, observing what everyone was doing to fill the day."
    "Some were carrying groceries, others were chatting with friends, and every shop I saw had their lights on, booming with customers."
    pc "Isn't it so nice, mister?"
    "Slightly startled, I turn to see a young girl grinning from eye to eye, her body tilted up to me."
    bw "Little girl, do you not have a parent to attend to?"
    pc "Me and my friends were playing tag, but I saw you, so I came over!"
    pc "Are you new here? I've never seen a face like yours before."
    bw "It appears so. "
    extend "It's definitely different from what I'm used to."
    pc "Are you going to stay? Everyone who enters Lumikylä always stays."
    pc "We never know what's out there, but it's incredible here!"
    bw "I'm not sure yet. I just woke up with no recollection, and I'm trying to figure out my next course of action."
    "The girl paused for one moment, lost in thought, before giving a fair nod."
    bw "Oh, little miss, do you happen to know where the post office is? I'm told to find work there for the time being."
    pc "Yes mister, it's just down the street. You can't miss it."
    bw "Much appreciated."
    "Taking her words into directions, I marched down the blanketed roads while sightseeing the brightly decorated homes and stores in the process."
    jump postoffice

    ##can add more locals here, so more variety of people in the street as he searches for post office. Doesn't need to have sprites, just names.

label postoffice:
    window hide
    pause 0.7
    play audio "audio/snowsteps.ogg" volume 1.7
    scene bg postoffice
    show film at bln_add
    with dissolve
    pause 1.7
    window show
    "Soon I found myself standing sternly in front of the new workplace I would clock in if I sure am staying."
    "The building was quaint and built with angrily red brick. There's also a small sign above the door that reads 'Lumikylä Post Office.'"
    stop sound fadeout 1.4
    stop music fadeout 1.4
    "I swung the door open and stepped inside, where only one mail carrier was sorting through letters and packages in large sacks."
    "Noticing me, he abandoned his work simply to chat, bearing another bright face."
    pw "Ah, good morning friend! Do you require assistance?"
    bw "Yes, the mayor told me to come here for work. I'm a mailman by trade."
    pw "Terrific! We could use another mailman around here. It's just me and this other kid here."
    pw "Are you sure you are interested in the position?"
    bw "My mind's still foggy. "
    extend "Could you perhaps tell me more about the career and our routes?"
    pw "Very well! You'll be delivering mail here in Lumikylä. It's a small village, so it's really straightforward."
    "He hands me a pamphlet from a shelf behind the counter with further information about the job, including schedules and onboarding papers."
    "Scanning across the paper, what my head managed to store was the fair pay, and the undemanding work. "
    extend "Better than my workplace back home."
    "He feels absolutely eager to have me sign."
    bw "Do I ever have to leave the town? To recieve imports?"
    pw "No, not at all. Everything is handled within it!"
    "A village with no imports? That's odd. "
    extend "How can the mail economy thrive without imports or exports?"
    "I'm afraid everything really is too convenient. Too... unnatural."
    bw "Sorry, I don't quite follow. How do you receive mail from outside this place?"
    pw "I beg your pardon? There isn't any mail outside anywhere. We only handle our own mail here."
    "I stared at him, trying to process this newfound information."
    "There isn't a single sense. How can a town survive without any contact with the outside world? And why is this so normal to everyone here?"
    bw "Does it not bother you in your sleep?"
    bw "Quite frankly, what if a sender from outside needs to mail to a reciever here?"
    pw "Well it's hard to imagine if it never has happened, and possibly never will.."
    pw "It feels unnecessary to worry about that. Let's ought to focus on keeping up a spotless record, shall we?"
    "I can't believe this. I feel like I'm in a dream, or a nightmare."
    pw "So will Mr. Future Mailman take the position or not? The sooner you do, the better."
    bw "Will you not do any background checks or interviews? It's often the rules."
    pw "No need. You look trustworthy enough."
    "These people are too lenient, or maybe too desperate. I don't know which is worse..."
    "As I was debating whether I pick the pen up or not, the doors flung open and the cop, [plshort] from earlier, comes in to interrupt our ordeal."
    show pl happy:
        xalign 0.5
        yalign 1.0
    with dissolve
    pla "We meet again [bwshort]! the mayor has reported that your lodging is ready."
    pla "You may follow me to your new home, unless you know your directions."
    "I haven't agreed with anything yet, and they already found me a home?"
    "It's all happening too fast, like a whirlwind."
    bw "Mind you excuse me while I think about... everything? "
    extend "This is all so very strange."
    hide pl happy
    show pl boast:
        xalign 0.5
        yalign 1.0
    pla "Of course, take as much time as you comfortably need. But I suggest making it quick, as the mayor is eager for you to settle in."
    hide pl boast
    show pl happy:
        xalign 0.5
        yalign 1.0
    "I nod slowly, grabbing a stool nearby to sit down and ponder."
    "On one hand, I want to get back to my old life. "
    extend "On the other hand; free housing, my job with better pay, and such a lively community to walk away from."
    "It's paradise, but at what cost? I don't know if I can trust these people, or if there's something hiding out there."
    "Is there?"
    show screen popup("Make your choice.")
    window hide
    menu:
        "Enjoy your new home.":
            jump stayending
        "Seek the truth.":
            jump actending

label stayending:
    window show
    bw "Sure thing, just let me apply first, and then I will catch up."
    show screen popup("You decided to stay in Lumikylä after all.")
    pla "Absolutely. I'll wait outside while you do what you'll do."
    hide pl happy with dissolve
    "With confirmation of each other, [plfull] left me in the office, bringing back the semi-peacefulness of the interior."
    play sound "audio/children.ogg" volume 0.5 fadein 1.4 loop
    play music "music/villagesong.ogg" volume 0.4 fadein 1.4 loop
    scene bg sky
    show film at bln_add
    with dissolve
    "After filling in papers, I met him outside who really was waiting on me, leaning against the wall and all."
    pla "You done? Then come on, let's go. Your new home is just a jog away."
    play audio "audio/snowsteps.ogg" volume 1.7
    "With a deep sigh, I kept my pace while he lead the way."
    "The thought of having a place to stay, and my decent job again, was too tempting to resist compared to my previous circumstances."
    "I've dealt with enough uncertainty and confusion, and I just want to settle down and have some stability."
    "Maybe this is for the better."
    stop sound fadeout 1.4
    stop music fadeout 1.4
    window hide
    scene bg black
    show film at bln_add
    with dissolve
    pause 2.0
    window show
    "..."
    pla "I hope your new home pleases you, [bwfull]! Make sure to appreciate it, as well as the rest of Lumikylä."
    pla "There's truly no place like it."
    bw "Great."
    "Giving me the keys, I took a tour around the house, seeing the living room, kitchen, and my bedroom."
    "It was a small but cozy place, better than what I bought with my own dollars. Perhaps I really will live here for a long time."
    "After that, I was introduced to some of my neighbors, who welcomed me with open arms as if I've been here for years."
    "[plshort] leaves me to settle in, and I take a moment to look around."
    "My mind races, thinking about the future and what it beholds. "
    extend "I still don't know if I'll ever find my way back, but for now, I'm content on making an impact here."
    "Resting on my bed, I close my eyes as I drift off to sleep, a sense of peace washing over me, which I haven't felt in a while."
    window hide
    pause 2.0
    play music "music/villagesong.ogg" volume 0.4 fadein 1.4 loop
    scene bg postoffice
    show film at bln_add
    with dissolve
    pause 1.7
    window show
    "Days turned into weeks, and weeks turned into months. I settled into my new life in Lumikylä, working my usual routes and greeting everyone as I pass by."
    "I can't believe I'm saying this, but it was simple, and fulfilling."
    "I found joy in the little things, like delivering to the residents, or engaging with the businesses it offers."
    pw "Great job today, [bwshort]! We really appreciate your hard work."
    bw "Oh, no need to be so praising. It's simply my duty."
    if attitude >= 1:
        "I even made some friends along the way, especially with [plfull] who helped me when I first arrived."
        "Everyone was always there to lend a hand or offer advice."
        "My co-worker would ask me too to grab a cup of coffee after work with him."
        "Obviously it's an offer I can't refuse."
    if attitude <= 0:
        "Sure I tend to myself mostly, but there still is comfort in the routine of my job and the beauty of the town."
        "No matter what, I still feel belonged."
    "Other than that, I can't help but continue wondering what else is out there, beyond the borders of Lumikylä."
    "..."
    "I suppose I'll never know."
    "But today, it's my {i}own{/i} quiet life."
    play sound "audio/children.ogg" volume 0.5 fadein 1.4 loop
    scene bg mainstreet
    show film at bln_add
    with dissolve
    "I realized that there aren't any seasons here, considering it's constantly cold and snowy, but it's the least of my worries."
    "A small price to pay for the peace in this town."
    window hide
    scene bg black
    show film at bln_add
    with dissolve
    pause 1.4
    window show
    "[vhfull] stood beside me while on her stroll around her own village, patting my back warmly."
    vh "I'm glad you decided to reconsider, [bwformal]. We are lucky to have you."
    "It's laughable, remembering myself waking up here and rambling about my old life, only to become a vital part in the very community."
    bw "Was I? Perhaps I've always been here."
    "She gave an audible chuckle, clearly pleased."
    if attitude >= 2:
        "Then, she leaned a little on me, grown to have trusted me dearly."
        vh "If you ask me, [bwshort], this is where you should've been."
        bw "I think you're right."
    "While I sip my coffee on the busy street, I notice a small eye in the sky, staring into my presence from the top of the sweet shop."
    "It's judging, and it feels so personal, making my hands clamming up. Was this a UFO? And why does it have such an effect on me?"
    "I gulp in this strange staring contest, up until I blink, and it's gone now."
    "Did I imagine it?"
    vh "[bwformal]? Am I bothering you?"
    "Snapping back, I fake a small smile."
    bw "No you're not, Mayor. Why would I be?"
    bw "It's not as if I'd ever leave this place anymore."
    window hide
    $ renpy.pause(5.2, hard=True)
    jump stinger1

label actending:
    window show
    bw "I apologize to tell you this [plfull], but I'm not going to."
    show screen popup("You decided to challenge the status quo and seek the truth.")

    show pl neutral:
        xalign 0.5
        yalign 1.0
    with dissolve
    pla "Oh. Are you sure?"
    bw "Devastatingly sure, [plfull]. I don't belong here."
    pla "I'm so sorry you feel that way. You should know, Lumikylä always has room for you."
    "I roll my eyes. He seriously needs to stop this facade. Does he not question a single thing about his strange life here?"
    bw "Do you both not wonder why you've never left this town? Is there anything to your life OUTSIDE of your job?"
    extend "Please, just think about this for one moment."

    if attitude >= 1:
        show screen popup("[plfull] and [pw] believes you.")
        "[plfull] stands in utter shock, he's doubting his entire existence."
        show pl confused:
            xalign 0.5
            yalign 1.0
        with dissolve
        pla "I... suppose you're right. Maybe there could be more out there. But how does this work? The roads are always closed down, it's not like we can leave."
        pw "Well, my route always ends at the edge of the town. There are footpaths out there, but I have never bothered to ponder where they lead."
        pla "I trust you, [bwshort]."
        bw "I'm going to the Christmas party to see if we can get more people to help us leave. Stay out here and get ready to go."
        "The officer nods, ready to bear arms if need be, while the postal worker hurries to back to gather his belongings."
        "Atleast I'm not alone in realizing this town is otherworldly, but it's all they know."
        hide pl confused


        scene bg mainstreet
        show film at bln_add
        with dissolve
        pause 1.7
        window show

        "I shuffle through the crowd, the street is decorated with streamers and wreaths celebrating the holiday."
        "The mayor mingles with her cabinet, when she spots me scanning the crowd."
        show vh happy:
            xalign 0.5
            yalign 1.0
        with dissolve
        vh "Hey! [bwshort]! Please, come over!"
        "I oblige with the mayor's request, navigating my way to her."
        bw "Hello [vhfull]. I would say it's a pleasure to see you, but that would be false. I need to speak with you about something serious, alone."
        "The mayor is taken aback, but wishes to appease me, so she steps aside from her followers, and contains herself."
        show vh neutral:
            xalign 0.5
            yalign 1.0
        with dissolve
        vh "Is something not up to par?"
        bw "No, I appreciate all you have done for me. However, you and I both know, this town is special-"
        vh "Well of course it is! It's Lumikylä-"
        "The mayor begins tripping over her words, eager to amend my concerns."
        bw "[vhfull], please, let me explain. When I arrived here, all I wanted to do, was go home. Not out of hatred for this town, but in sheer need."
        extend "But not a soul could tell me a way to leave. You, the mayor, couldn't come up with an exit plan either."
        bw "But then I realized why this town is so strange. No one, not even you, has made an attempt to leave."
        "I lock eyes with the mayor, as intently as she was with me when I arrived, in a last ditch effort to convince her."
        bw "I am going to leave, with or without you. You as the mayor, in order to serve your citizens, needs to give them the truth about their home, and what lies outside of it."
        "Her eyes water and fidget on everything but me. She struggles to swallow her pride."

        if attitude >=2:
            ##mayor believes u, so majority of town does as well
            show screen popup("The mayor believes you.")
            vh "So how do you suppose we go about this, [bwfull]."
            bw "We're going to need all the people we can. There's an old footpath near the edge of town that we can go down."
            vh "Alright, I can gather my folks, and we will head down there together."
            hide vh neutral
            "She disappears into the crowd, and just a few moments later, returns with a crew of all different professions, ready to head down to the border."
            "The postal worker and officer approach as well, ready for whatever is ahead for us."
            "We can only hope it is good."

            scene bg edgeoftown
            show film at bln_add
            with dissolve
            pause 1.7
            window show
            "The silence here is deafening, with the cold wind and locals accompanying me and the bright sun beaming into my eyes."
            pla "So this is the path, there's not much out here."
            bw "Well, would you like to find out?"
            pla "Might as well."
            "There's nothing left to do here but run."
            "Me and what feels like the entire town, run."
            "So I run. I go as fast as these old legs will take me. My body tires, but I reject its need to stop."
            "I hear the echoes of my girl's laugh, and the smell of my mother's cooking."
            "All I want is be back there."
            "Thump."
            "We all stop our run, and are bamboozled to how we've stopped."
            "The officer steps to the edge, only to see it the land has stopped. It's like the world stopped generating. There's an empty void."
            pla "I don't believe it..."
            "The post officer cowers in horror of our reality. There's nothing outside of Lumikya. No world."
            "My world crumbles in just a second."
            bw "There is no way out, is there?"
            "The mayor shakes her head in disapproval."
            "I have a loss of words. This simply cant be. This cannot be my reality."
            "So I call out to world."
            bw "You're playing with us, right?"
            vh "Maybe there's a logical explanation behind this, it's quite possible something happened?"
            "I rub my eyes repeatedly, maybe I am just going insane."
            "Yet still, there's an emptiness in the road. The terrain just ends."
            "The officer attempts to shoot the void, hoping we can find any semblance of reality. Yet, the bullet doesn't bounce, doesn't crumple, it goes through the void, and ceases to exist."
            "We're in some sort of sick joke."
            extend "And so, I start praying. To any God. To anyone that would listen."
            "When I open my eyes again, there's an eye in the sky, with it's sole focus on us."
            pw "Oh my..."
            "I feel captive to it's stare, as if there's nothing else in the world to look at, and yet I don't blink."
            "I hear a few people running back to town, while me, the mayor, and the officer continue this stare down."
            "The eye doesn't blink or stand down. It towers over us."
            "This thing, this town, it wont rule me."
            extend "I'll be damned if I let it."

            scene bg snowglobe:
                xalign 0.5
                yalign 0.5
                zoom 1.25
                ease 10.0 zoom 1.0
            with fade

            jump stinger2
        else:  
            ##mayor does not believe, only minority of town comes along   
            show screen popup("The mayor does not believe you.")
            vh "This is preposterous, [bwfull]. I think you may need to see the doctor, you sound unwell."
            "She avoids eye contact again. She knows I'm right, but cannot bring herself to accept reality."
            bw "Well, I'm leaving, [vhfull]. It was a pleasure to make your acquaintance."
            "She opens her mouth, only to bite her tongue. She watches me leave, full of fear."
            hide vh neutral
            "I rush ahead to find the postal worker and officer. "
            pla "How did it go with the mayor? Were you able to get anyone else to help us?"
            bw "Unfortunately, no. But, I don't think we need them. Let them live in their lies."
            "We head for the border, ready for whatever is ahead for us."
            "We can only hope it is good."

            scene bg edgeoftown
            show film at bln_add
            with dissolve
            pause 1.7
            window show
            "The silence here is deafening, with the cold wind and few locals accompanying me and the bright sun beaming into my eyes."
            pla "So this is the path, there's not much out here."
            bw "Well, would you like to find out?"
            pla "Might as well."
            "There's nothing left to do here but run."
            "Me, the officer, postal worker, and the few locals they gathered, run."
            "So I run. I go as fast as these old legs will take me. My body tires, but I reject its need to stop."
            "I hear the echoes of my girl's laugh, and the smell of my mother's cooking."
            "All I want is be back there."
            "Thump."
            "We all stop our run, and are bamboozled to how we've stopped."
            "The officer steps to the edge, only to see it the land has stopped. It's like the world stopped generating. There's an empty void."
            pla "I don't believe it..."
            "The post officer cowers in horror of our reality. There's nothing outside of Lumikya. No world."
            "My world crumbles in just a second."
            bw "There is no way out, is there?"
            "I have a loss of words. This simply cant be. This cannot be my reality."
            "So I call out to world."
            bw "You're playing with us, right?"
            "I rub my eyes repeatedly, maybe I am just going insane."
            "Yet still, there's an emptiness in the road. The terrain just ends."
            "The officer attempts to shoot the void, hoping we can find any semblance of reality. Yet, the bullet doesn't bounce, doesn't crumple, it goes through the void, and ceases to exist."
            "We're in some sort of sick joke."
            extend "And so, I start praying. To any God. To anyone that would listen."
            "When I open my eyes again, there's an eye in the sky, with it's sole focus on us."
            pw "Oh my..."
            "I feel captive to it's stare, as if there's nothing else in the world to look at, and yet I don't blink."
            "I hear the post office worker running back to town, while me and the officer continue this stare down."
            "The eye doesn't blink or stand down. It towers over us."
            "This thing, this town, it wont rule me."
            extend "I'll be damned if I let it."

            scene bg snowglobe:
                xalign 0.5
                yalign 0.5
                zoom 1.25
                ease 10.0 zoom 1.0
            with fade


            jump stinger2


    if attitude <= 0:
        ##nobody believes you, you take on the barrier alone
        show screen popup("[plfull] and [pw] refuse to believe you.")
        "[plfull] tries to comprehend what I'm suggesting, but only lets out an awkward chuckle."
        pla "I..."
        "He pauses, choosing his next words carefully."
        pla "I don't want to offend you, [bwfull], but you sound like you need a cup of hot cocoa."
        "The postman shrugs the idea off, and disappears into the back of the post office."
        pla "Me, the mayor, we just want you to be happy. I don't know what we've done to make you so distrustful."
        "He's genuinely disappointed with me, almost as if he has completely given up in trying to assist me."
        pla "I'm going to go... I hope you'll come to your senses, [bwfull]."
        "Great. I'm all alone in this insanity. If I cannot convince them, there's no hope in convincing the mayor."
        hide pl neutral
        "I figure the best thing to do is walk till I reach the end of the town."

        scene bg mainstreet
        show film at bln_add
        with dissolve
        pause 1.7
        window show

        "I step out of the post office and shuffle through the crowd, the street is decorated with streamers and wreaths celebrating the holiday."
        "The mayor mingles with her cabinet, when she spots me passing through."
        show vh happy:
            xalign 0.5
            yalign 1.0
        with dissolve
        vh "Hey! [bwshort]! Please, come over!"
        "I ignore the mayor, and head straight for the edge of town."
        hide vh happy

        scene bg edgeoftown
        show film at bln_add
        with dissolve
        pause 1.7
        window show
        "The silence here is deafening, with only the cold wind accompanying me and the bright sun beaming into my eyes."
        "There's nothing left to do here but run."
        "Run home, to my family, to my life."
        "So I run. I go as fast as these old legs will take me. My body tires, but I reject its need to stop."
        "I hear the echoes of my girl's laugh, and the smell of my mother's cooking."
        "All I want is be back there."
        "Thump."
        "My body topples over. It appears I've hit something, but nothing is there, just the edge of the world."
        bw "Am I seeing things? Where did the rest of the road go?"
        "I attempt to walk straight, but my foot hits the barrier as well."
        bw "An invisible force field? Seriously?"
        "My world crumbles in just a second."
        extend "There is no way out, is there?"
        "I have a loss of words. This simply cant be. This cannot be my reality."
        "So I call out to world."
        bw "You're playing with me, right?"
        "I rub my eyes repeatedly, hoping maybe I am just going insane."
        "Yet still, there's an emptiness in the road. The terrain just ends."
        extend "And so, I start praying. To any God. To anyone that would listen."
        "When I open my eyes again, there's an eye in the sky, with it's sole focus on me."
        "Regret, fear, denial, doubt, all wash over me."
        "And somehow, I dont cower in fear, I dont bend to it's will. I stare only in defiance."
        "The eye doesn't blink or stand down. It towers over me."
        "This thing, this town, it wont rule me."
        extend "I'll be damned if I let it."

        scene bg snowglobe:
            xalign 0.5
            yalign 0.5
            zoom 1.25
            ease 10.0 zoom 1.0
        with fade

        jump stinger2


    ##Icey's Idea: Try rallying the locals to leave with you, maybe fail, and just run to nowhere, but then hit an invisible barrier, breaks down mentally, and an eye pops up in the sky (very paranormal vibes)
    ##Zoom out to snowglobe
    ##Whatever it is, it's the true ending ig

    return
