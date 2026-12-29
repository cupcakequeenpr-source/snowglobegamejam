default attitude = 0

label start:
    $ renpy.music.play("audio/static.ogg", channel="noise", loop=True, if_changed=True)
    stop music
    scene black
    show film at bln_add
    $ renpy.pause(2.4, hard=True)
    if not persistent.namsty_chs:
        call screen namestyle with dissolve
        call updt_chrnames
    $ renpy.pause(4.0, hard=True)
    show text "{size=38}Episode X: Village Sweet Village{/size}" with dissolve
    $ renpy.pause(5.0, hard=True)
    hide text
    with dissolve
    $ renpy.pause(3.7, hard=True)
    "Witness a clueless postman named [bwfull], one whose route used to end at screen doors and magnolias."
    "Maybe a trip to a bar if he's hankering for a sip after a long day."
    "That is until the trip made the pavement vanish, and left him standing knee-deep in harsh winter."
    "No memory of the crossing, no map for the thaw, only the quiet pull of something tucked inside the pines where the stoves never cool and nobody ever packs a bag."
    "In just a moment, [bwshort] will learn the oldest price of contentment..."
    "Where a place gives you everything you didn't know you were missing, and where you may never find the road that lets you leave such certain place."
    window hide
    pause 2.0
    scene bg snowyforest
    show film at bln_add
    with dissolve
    pause 1.5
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
    "So slowly and steadily, I trudged through the deep snow and followed this peculiar route through the trees."
    "The adventure itself came short of exhilirating. "
    extend "The forest was strangely quiet, save for the occasional rustle of branches."
    "The sky as well looked odd, or maybe it's my paranoia kicking in."
    bw "I'm starting to get the impression that I did end up in Canada."
    bw "Or Michigan."
    "I kept on conversing with myself, ignoring my own heeds."
    "Eventually with the forest behind me, I saw faint golden lights in the distance, enough to make me stop and stare in excitement."
    bw "Is that, a settlement?"
    "Unless it's a bunch of fireflies, it sure appeared like it."
    bw "Yes! Civilization!"
    bw "Oh thank heavens, I'm not in the middle of nowhere after all."
    "Adjusting my hat and bag, I doubled my speed over to the town, as I watched it grow closer."
    window hide
    jump village

label village:
    pause 0.7
    scene bg mainstreet
    show film at bln_add
    with dissolve
    pause 1.7
    window show
    "As snowfall began falling rapidly to touch the ground, what opened beyond my eyes was nothing like the city I've spent my whole lifetime in."
    "It was a picturesque town full of color, where shops and houses lined the streets, and decorative garlands hung between them."
    "Small lanterns illuminated the walkways, and colorful ribbons have been tied around the lampposts, giving it a very festive vibe for the month."
    "Several residents walked through the square, carrying baskets and greeting one another."
    "A group of children were playing in the snow nearby."
    "Somewhere in the distance too, a cheerful melody played through loudspeakers across town."
    "This place seems unusually lively for such a cold morning."
    show bw_scanning at left with moveinleft
    bw "Goodness, they've certainly gone to some trouble with the decorations."
    bw "Ribbons, lanterns, wreaths..."
    bw "I would live here if I could, but I must focus on the bigger issue first."
    "I approached an object standing nearby, and turns out, he was a police officer."
    show pl_scanning at right with moveinright
    "He wore a police hat with a thick belt of gear and an ID, and was standing there, observing the morning activities."
    show bw_asking at left 
    bw "Excuse me, officer, sir?"
    "Seeing me, he already had a welcoming smile on him."
    show pl_smile at right
    pl "Fine morning mister, I don't think I've ever seen you here before, you must be new!"
    show bw_sarcastic at left
    bw "Well, I suppose that's putting it mildly."
    "Do I really look that foreign? Wow."
    show bw_asking at left
    bw "If I may trouble you, mind you tell me where exactly I am?"
    pl "Why, you're in Lumikylä of course! The most pleasant village you never want to leave!"
    show bw_confused at left
    bw "Lumi what now?"
    pl "Lumikylä! It's Finnish for \"Snow Village\". Are you implying you do not know it?"
    bw "I don't even know what \"Finnish\" is. Are we anywhere in America?"
    show pl_laugh at right
    "He chuckled, clearly amused."
    pl "Well it matters less than you think. So tell me, what brings you here? I don't think I've ever seen a new face here... well ever!"
    "When I traversed here, I assumed I would be the nosy one. "
    extend "Perhaps I'm wrong."
    window hide
    menu:
        "Be agitated.":
            $ attitude -= 1
            window show
            show bw_annoyed at left
            bw "I'm afraid it is none of your business."
            bw "Just tell me how I can leave this goddamn town, village, whatnot of yours!"
            "Instantly I regretted my words, since I forgot he's a police officer."
            show screen popup("The officer did not appreciate that.")
            "But surprisingly, he only bore a frown. Not a disappointed frown either."
            show pl_frown at right
            pl "That's not very civilized of you, mister!"
            "I rolled my eyes and crossed my arms. "
            extend "I was getting sort of impatient."
            pl "But okay... I can assist you to city hall for now. Maybe the mayor can temper your worries!"
            pl "We do advise you stay. We're sure this town can satisfy you someway in due time!"
            bw "Great, lead the way then, sir."
            "After the tension has subsided, the police officer personally led me through the lit streets, passing by locals handling their day-to-day routines."
            jump mayrhall

        "Stay composed.":
            $ attitude += 1
            window show
            show bw_confused at left
            bw "I don't know. All I recall was going home, fainting, and waking up in a forest near here."
            bw "I really wish to go home. I have a job, and a family to return to..."
            show screen popup("The officer appreciated your honesty.")
            "He bit his lip, formulating something in his mind before responding swiftly."
            show pl_sympathy at right
            pl "Oh dear, I apologize for your circumstances."
            pl "Perhaps if you let me assist you to the city hall, maybe the mayor can help you get settled!"
            pl "You can rest up, take the scenery in, and we'll figure the rest out soon!"
            bw "Alright then, sir..."
            "After a short reassurance in the middle of the square, the police officer made sure to stick to the route to town hall while I stuck behind."
            "Sure is a way for a better look into the people I might manage with soon."
            jump mayrhall

label mayrhall:
    "And it's as if everywhere I go, it was bustling like a fish market. "
    extend "Except fish markets are grimier than this."
    show pl_smile at right
    pl "Oh, I almost forgot! I allow you to call me [plfull], or just [plcasual]."
    pla "What about you?"
    bw "[bwfull]."
    pla "A very sweet name your parents gave!"
    show bw_annoyed at left
    bw "Don't talk about my parents."
    window hide
    pause 0.7
    scene bg mayrhall
    show film at bln_add
    with dissolve
    pause 1.7
    window show
    "After a few minutes, me and [plshort] were already standing by the mayor's office."
    pl "Now, I don't know if the mayor is in, but it never hurts to knock, does it?"
    vh "Come in!"

    scene bg mayroffice
    show film at bln_add
    with dissolve
    window show
    vh "Now who would you be?"
    bw "My name is [bwfull]. I'm a postman, and I woke up in a forest near here. Do you know the nearest bus station or train station?"
    "The mayor furrows his brow, and looks at me with a concerned expression. Almost as if he couldn't comprehend what I just said."
    vh "The roads are closed due to the snow, and I don't remember the last time a bus or train came through here. But if you're looking for work, we do have a few job openings in town. We could use a postman, especially with Christmas coming up."
    "He smiles warmly, and gestures towards a chair for me to sit in."
    bw "I don't think you quite understand. I have a family and a home to return to. I just need to find a way back."
    vh "I understand your predicament sir, I can reach out to the city, but with the roads closed, it may take some time. In the meantime, we can offer you a place to stay. It's really not so bad here, and we have a lot of friendly people in town."
    "The mayor leans in intentionally with a sweet grin."
    vh "Trust me, I don't think you'll want to leave once you get settled in. Lumikylä is a wonderful place to live, I think you'll find it quite charming, if I say so myself."
    menu:
        "Question the mayor.":
            $ attitude -= 1
            bw "I get the feeling that you are trying to keep me here, and I'm afraid I don't give a shit about living in a borderline christmas postcard. I need to find a way back home."
            show popup("The mayor does not appreciate your lack of trust.")
            vh "I-I assure you, sir, I have no intention of keeping you here against your will. I just want to help you find a place to stay while we figure out how to get you back home."
            "The mayor sighs, and looks down at his hands in disappointment. He genuinely seems concerned for my well-being. Maybe I am the crazy one here."
            if attitude < 0:
                pl "Sir, please calm down. The mayor is only trying to help you."
            
            vh "In the meantime, I think you should take a look around town, and I'll have emergency lodging arranged for you by end of day."
            bw "Thanks."
            "I leave both the mayor and police officer behind, and head out into the town square to take in the sights and sounds of Lumikylä as I wait for the mayor to arrange lodging for me and contact the city for help."
            jump busystreetbgscene

        "Ask about the town.":
            $ attitude += 1
            bw "What can you tell me about Lumikylä?"
            show popup("The mayor seems to appreciate your interest in the community.")
            vh "Well, it's a small town, but we have a strong sense of community. We have a lot of local businesses, and we try to support each other as much as possible. We also have a lot of events throughout the year, especially during the winter months. It's a great place to live, and I'm proud to be the mayor here."
            ##add more than transition to busystreetbgscene
            jump busystreetbgscene

        "Stay silent.":
            "I survey the mayor's office, taking in the details of the room. The walls are adorned with various awards and certificates, and there are several framed photographs of the mayor with different people. He's proud of his little town."
            vh "You alright sir?"
            bw "Yes, yes. Sorry, I was just taking in the details of your office. It's quite impressive."
            vh "Thank you, I'm very proud of my town and the work we do here. We have a great community, and I'm always looking for ways to improve it."
            ##add more than transition to busystreetbgscene
            jump busystreetbgscene

    ## mayor yap, questioning mayor and the locals, after that jumps to village bg scene again (or in front of a post office showing potential job again if they stay)

label busystreetbgscene:
    scene bg busystreet
    "I take in the busy street scene, with people bustling about, going about their daily routines. The town seems to be alive, almost picturesque, and I can't help but feel a sense of curiosity about this place."
    "I stand on the side of the street, observing the locals as they go about their day. Some are carrying groceries, others are chatting with friends, and a few kids are making snowmen."
    pc "It's nice right?"
    "I turn to see a woman in a candy striped uniform, as if its 1950s, with a warm smile on her face."
    bw "I've never been to a town like this before. It's definitely different from what I'm used to."
    pc "I'm Penny, a waitress at the diner down the street. Are you going to stay?"
    bw "I'm not sure yet. I just woke up here, and I'm trying to figure out how to get back home."
    pc "Wow, thats strange."
    "Penny pauses for a moment, lost in thought, before continuing."
    pc "Huh, now that I think about it, I've never met anyone from outside of Lumikylä. I guess you are the first one!"
    bw "Do you know where the post office is? I might be able to find some work there while I figure things out."
    pc "Sure, it's just down the street. You can't miss it."
    bw "Thanks, Penny. I appreciate it."
    "I head down the street, following Penny's directions, and soon find myself in front of the post office. The building is quaint, with a small sign above the door that reads 'Lumikylä Post Office'."
    ##can add more locals, didn't feel right putting them in mayors office since why would ppl just hangout at the mayors office (only office workers would), more variety of people in the street as he searches for post office
    
    scene bg postoffice

    ##chats with postal worker, they offer a job, then pl comes in letting bw know lodging is ready, then major choice occurs: follow him to new home and stay forever in the boring cycle, or start the questioning of locals and find the truth behind this town yourself

    

    ## here just some chatter before they take protag to new home

label stayending:


label actending:


    return
