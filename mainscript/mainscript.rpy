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
    "I approached an object standing nearby, and turns out, he was a police officer."
    "He wore a police hat with a thick belt of gear and an ID, and was standing there, observing the morning activities."
    bw "Excuse me, officer, sir?"
    "Seeing me, he already had a welcoming smile on him."
    pl "Fine morning mister, I don't think I've ever seen you here before, you must be new!"
    bw "Well, I suppose that's putting it mildly."
    "Do I really look that foreign? Wow."
    bw "If I may trouble you, mind you tell me where exactly I am?"
    pl "Why, you're in Lumikylä of course! The most pleasant village you never want to leave!"
    bw "Lumi what now?"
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
            "Instantly I regretted my words, since I forgot he's a police officer."
            show screen popup("The officer did not appreciate that.")
            "But surprisingly, he only bore a frown. Not a disappointed frown either."
            pl "That's not very civilized of you, mister!"
            "I rolled my eyes and crossed my arms. "
            extend "I was getting sort of impatient."
            pl "But okay... I can assist you to city hall for now. Maybe the mayor can temper your worries!"
            pl "We do advise you stay. We're sure this community can satisfy you someway in due time!"
            bw "Great, lead the way then, sir."
            scene bg sky
            show film at bln_add
            with dissolve
            "After the tension has subsided, the police officer personally led me through the lit streets, passing by locals handling their day-to-day routines."
            jump mayrhall

        "Stay composed.":
            $ attitude += 1
            window show
            bw "I don't know. All I recall was going home, fainting, and waking up in a forest near here."
            bw "I really wish to go home. I have a job, and a family to return to..."
            show screen popup("The officer appreciated your honesty.")
            "He bit his lip, formulating something in his mind before responding swiftly."
            pl "Oh dear, I apologize for your circumstances."
            pl "Perhaps if you let me assist you to the city hall, maybe the mayor can help you get settled!"
            pl "You can rest up, take the scenery in, and we'll figure the rest out soon!"
            bw "Alright then, sir..."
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
    scene bg postoffice
    show film at bln_add
    with dissolve
    pause 1.7
    window show
    "Soon I found myself standing sternly in front of the new workplace I would clock in if I sure am staying."
    "The building was quaint and built with angrily red brick. There's also a small sign above the door that reads 'Lumikylä Post Office.'"
    "I opened the door and stepped inside, where a postal worker was sorting through letters and packages."
    pw "Oh, hello there! Do you need assistance?"
    "He looked up from his work, and gave me a warm smile."
    bw "Yes, I was told to come here for work. I'm a mailman by trade."
    pw "Perfect! We could use another mailman around here. Are you interested in the position?"
    bw "Not sure yet. Could you tell me more about the job? Where would you have me deliver mail to?"
    pw "Of course! You'll be delivering mail here in Lumikylä, its really straightforward. It's a small town, so the system is simple."
    "He hands me a pamphlet with information about the job, including the routes and schedules, and onboarding papers."
    extends "I take a look at the pamphlet, and it seems like a decent job. The pay is fair, and the work is not too demanding. But he feels eager to have me sign."
    bw "Do I ever have to leave the town? To recieve imports from other towns?"
    "What? This town has no imports? That seems odd. How can a town survive without imports or exports?"
    pw "No, not at all. Everything is handled within the town."
    "My suspicion grows. Everything I'm seeing is too perfect. Too convenient. Too... unnatural."
    bw "Sorry, I'm confused. How do you receive mail from outside the town?"
    pw "Huh? There isn't any mail from outside the town. We only take care of our own mail here."
    "I stared at him, trying to process what he just said. It doesn't make sense. How can a town survive without any contact with the outside world? And why is this so normal to everyone here?"
    bw "That doesn't creep you out? I mean, what if someone outside the town needs to send mail to someone here?"
    pw "I guess we would take care of that if it ever happened, but it never has. And frankly, I don't think it ever will, feels unnecessary to worry about it."
    extends "So are you going to take the job or not? I really would like you to start as soon as possible."
    "Jeez. Something's really wrong if they hired me on the spot without any background checks or interviews. These people are too trusting, or maybe too desperate. I don't know which is worse."
    "As I'm preparing to respond, the door opens and the cop from earlier comes in, interrupting our conversation."
    p1 "Hey, [bwshort], the mayor said your lodging is ready. You can follow me to your new home."
    "New home? I didn't even agree to stay here yet. I was just trying to figure out how to leave."
    bw "Can I have a moment to think about this? I haven't decided if I want to stay here or not."
    p1 "Of course, take your time. But I suggest you make a decision soon, as the mayor is eager to have you settled in."
    "I don't know what to do. On one hand, I want to leave and find my way back home. On the other hand, this town seems too perfect to just walk away from. I need to make a decision."
    extends "I can have a picturesque home, a job, and a community that seems to care about me. But at what cost? I don't know if I can trust these people or if there's something more occuring. It could just be too good to be true."

    menu:
        "Follow the officer to your new home.":
            p1 "Alright, let's go. Your new home is just down the street."
            show screen popup("You decided to stay in Lumikylä.")
            jump stayending
        "Rally the locals to leave with you and try to find the truth.":
            bw "Sorry, I can't stay here. I need to get back to my family and my life. Thanks though, I appreciate the offer."
            show screen popup("You decided to challenge the status quo and seek the truth.")
            jump actending

    ##Follow him to new home and stay forever in the boring cycle, or (see actending)

label stayending:
    window hide
    pause 0.7
    scene bg newhome
    show film at bln_add
    with dissolve
    pause 1.7
    window show
    "After a moment of contemplation, I decided to follow the officer to my new home. The thought of having a place to stay and a job to do was too tempting to resist."
    "I've dealt with enough uncertainty and confusion, and I just want to settle down and have some stability in my life. Maybe this is for the better."
    
    pl "Welcome to your new home, [bwshort]! I hope you enjoy Lumikylä. There's truly no place like it."
    bw "Thanks, [plcasual]."
    "The officer gave me a tour of the house, showing me the cozy living room, the kitchen, and the bedroom. It was a small but comfortable place, and I can see myself living here for a long time."
    "He also introduced me to some of the neighbors, who were all friendly and welcoming. It felt good to be part of a community again."
    "He leaves me to settle in, and I take a moment to look around my new home. It's not what I expected, but maybe that's a good thing. Sometimes, change is good I suppose."
    "My mind races, thinking about the future and what it holds. I don't know if I'll ever find my way back home, but for now, I'm content to stay here and make a life for myself in Lumikylä."
    extends "My eyes close as I drift off to sleep, feeling a sense of peace and belonging that I haven't felt in a long time."

    window hide
    pause 0.7
    scene bg postoffice
    show film at bln_add
    with dissolve
    pause 1.7
    window show
    "Days turned into weeks, and weeks turned into months. I settled into my new life in Lumikylä, working as a mailman and becoming part of the community."
    "Life was simple, but fulfilling. I found joy in the little things, like delivering letters and packages to the residents, and seeing their smiles when they received them."
    pw "Great job today, [bwshort]! The residents really appreciate your hard work."
    bw "Thanks. It's been a pleasure working here."

    if attitude >= 1:
        "I even made some friends along the way, like the postal worker and the officer who helped me when I first arrived. They were always there to lend a hand or offer advice."
        pl "Hey, [bwshort], want to grab a cup of coffee after work?"
        bw "Sure, that sounds great."
    if attitude <= 0:
        "I kept to myself mostly, but I still found comfort in the routine of my job and the beauty of the town."
        "It's a quiet life, but it's mine. But I can't help but wonder what else is out there, beyond the borders of Lumikylä. Oh well, I suppose I'll never know."


    window hide
    pause 0.7
    scene bg mainstreet
    show film at bln_add
    with dissolve
    pause 1.7
    window show

    "I realized that there aren't any seasons here, and the weather is always cold and snowy. But I don't mind. It's a small price to pay for the peace in this town."
    "The mayor stands beside me, smiling warmly."
    vh "I'm glad you decided to stay, [bwshort]. Lumikylä is lucky to have you."
    extends "It's so funny, just a few months ago you ran in here, desperate to leave, rambling about your family and life, and now you're a vital part of our community."
    bw "Was I? I thought I've always been here."
    "The mayor's taken aback for a moment, but shrugs her doubts off."
    "Maybe I was lying to myself back then. What family? I don't know anymore."
    "Not like it matters. I have a home, a job, and a community that cares about me. That's all I need."
    if attitude >= 2:
        "The mayor leans on my shoulder, she's grown to trust me."
        vh "If you ask me [bwshort], this is where you belong."
        bw "I think you're right."
 

    "We sip our coffee on the busy street, and I notice an cuckoo bird staring into my very being from the top of the sweet shop."
    "It's judging, and it feels so personal. I feel my hands clamming up. Why does this random bird have such an affect on me?"
    "I gulp in this strange staring contest and I blink. It's gone now. Did I imagine this?"
    vh "You alright?"
    "I fake a smile, no one needs to worry about me."
    bw "Of course. Why wouldn't I be?"

    ##ends with a zoomout of snowglobe showing he's trapped
    ##Berry decides to stay after all (Not the intended ending, maybe ends off weirdly)

label actending:

    ##Icey's Idea: Try rallying the locals to leave with you, maybe fail, and just run to nowhere, but then hit an invisible barrier
    ##Whatever it is, it's the true ending ig

    return
