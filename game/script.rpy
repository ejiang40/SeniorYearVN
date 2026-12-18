# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character(None)

define jn = Character(None)
define n = Character(None, kind=nvl)

define j = Character("Jack")

define l = Character("Lucien")

define emi = Character("Emi")

# Length of audio/EmiChime.ogg, used to hold on Emi's camera reveal.
define EMI_CHIME_SECONDS = 23.6


# The game starts here.
label start:
    stop music fadeout 1.0
    play ambience "<loop 20>rain.ogg" volume 0.2
    pause 2.0
    n "...It was raining."
    n "I still remember that."
    n "It was raining, when I started walking away."
    pause 2.0
    nvl clear
    n "Each step I take from here..."
    n "and each day I wake up from now on..."
    n "I'll forget another part of you."
    n "That's just the way it is."

    pause 2.0

    n "After a while, the pieces of your face don't fit together anymore."
    n "The rain keeps falling, and I keep walking."

    nvl clear
    n "Pitter..."
    n "Patter..."
    n "Pitter..."
    n "Patter..."

    nvl clear

    n "A few steps more."

    n "I can't make you out anymore."

    n "The last thing to go, of course..."

    n "is the most treasured memory."

    nvl clear

    n "Under the bridge."

    n "It snowed so much that night."

    n "But, for some reason, I felt warmth."

    n "Warmth..."

    n "Warmth..."

    n "blushing red, and glowing under the bridge."

    pause 3.0
    nvl clear

    n "With each step, the rain washes it away."
    n "I look down at my feet."

    n "They move forward, one in front of the other, step by step..."
    nvl clear
    n "Pitter... Patter ... Pitter ...Patter..."

    pause 2.0
    nvl clear

    stop music fadeout 1.0
    stop ambience fadeout 1.5
    play music "audio/Sunset.wav" loop
    play ambience "<loop 20>cityambience.mp3" volume 0.2

    pause 2.0
    scene bg city_street4_ni with fade
    

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.



    e "...I'm walking home."

    show crowd with fade
    e "The sun is setting... it dyes the clouds pink in the hazy orange sky above me."

    e "People pass by around me... they’re also on their way home."

    e "I’m caught in the flow of people."

    e "The world is passing by."
    e "Some are together and talk and laugh with each other. Some are alone, and shuffle along with a  lonely step."

    e "...It's always like this."
    e "I’m always the one watching others pass by."

    e "...because there’s just nothing else to do while I’m walking home."

    e "Walking past the same buildings, the same people, and the same low, dusky orange sky I do every day."

    e "...Something interesting might still happen on my way home."
    e "..."
    e "I keep walking."

    e "I keep walking."
    hide crowd with fade
    pause 1.0
    e "As I was walking, a few faces to my left, he walked by me, though I didn’t know it at the time."
    show sprite jacksil with fade
    pause 2.0
    e "He walked past me."
    e "He broke off from the crowd I was in."
    e "Then, he disappeared."
    hide sprite jacksil with fade

    pause 2.0

    e "...On that day, he was just another face passing me by."
    e "..."
    e "What would have happened if we met, that day?"
    e "What would have happened if he saw me?"

    e "He was just a passerby."
    e "A nameless face that I saw and forgot that day."
    e "How many people have I passed like that?"
    e "How many of those people could I have met, like I ended up meeting him?"
    e "Could I have known them, like I ended up knowing him?"
    e "Could I have loved them, the way I, even I..."


    pause 3.5

    scene white with dissolve


    stop music fadeout 1.0
    stop ambience fadeout 3.0
    jump titlecard

    return

label titlecard:
    # Music guard: this scene starts silent, however it's reached.
    stop music fadeout 1.0
    stop ambience fadeout 2.0
    n "RetroFuturistic Hardware Presents..."
    nvl clear
    scene white
    play music "audio/HSmemory.ogg"
    pause 12.5


    show logo at logo_intro with Pixellate(2.0, 8)

    scene black
    show logo at logo_intro
    with flash
    pause 10.0


    scene black
    with Pixellate(2.0, 8)
    with Dissolve (1.0)
    stop music fadeout 2.0
    jump latenight

    return




label latenight:
    # Music guard: set this scene's audio explicitly, however it's reached.
    play music "audio/ambient.ogg" loop
    stop ambience fadeout 1.0
    # Half-asleep brain noise: the glitch calms down as Jack comes to.
    jn "{glitch=0.9}FlghfshgjfkhajkjgkGkkgkfhkajH{/glitch}"
    jn "{glitch=0.75}hkgkgjfhahsgdhkahshskaslskshsh{/glitch}"
    jn "{glitch=0.6}grjfkdkajsjslslshdhjsajshsjskssh{/glitch}"
    jn "{glitch=0.35}bdhnb{/glitch}"
    jn "{glitch=0.15}bdm.{/glitch}"

    jn "4 AM, again."
    scene bg room_night_lit with fade

    jn "..."

    jn "I had such a productive day. I woke up early. I went on a jog. I played the piano. I even studied! But because of you guys... all of that will be tossed to the wind."
    jn "It’s a basic tenet of self-improvement: When you don’t sleep, your body doesn’t grow, and your mind doesn’t learn."

    j "I just wanted to go to bed at a normal time...guys.. Please be serious with me. Seriously tell me, am I asking too much, if I just want one full night of sleep this summer?"

    jn "Tommy laughs. Lucien cackles."
    l "Every night you say this, Jack."
    jn "Lucien leans into his mic:"
    l "And every night, you’re the one begging us to stay awake at the end..."

    jn "Lucien goes back to playing online games with Tommy. Tommy somehow still has the energy to bounce up and down in his chair."
    jn "I look at Lucien’s face in the video call window. The twisted look in his eyes would creep me out more if I didn’t see it basically every night at this point."
    jn "The eyes, transfixed by the flashing and gunfire on his screen. A light thread of drool spindling down the corner of his mouth. And he’s.... happy. Happy that he gets to do this every night."
    jn "Maybe I’m happy right now too."
    jn "Happy to be able to stay up like this again. Watching my friends fry their brains. Talking with them about nothing until 4 in the morning."
    jn "We might be ruining our sleep schedule with this degenerate routine, but if I really hated it... wouldn’t I stop?"
    jn "It’s hard to stop in the moment."
    jn "And now, now, I do hate the routine."
    jn "Because everyone got tired and left the call."

    stop music fadeout 3.0
    jn "Every call must end eventually."
    jn "All the laughs disappear, and you’re left with nothing but your lonely, addled thoughts..."
    jn "Now I have to close my laptop, slide it off the bed, under it so I don’t step on it in the morning (never again), close my twitching eyes, pull the blanket over me, and lay down."
    jn "Augh... I can feel it... the hollow cave behind my eyes."
    jn "The dark, hollow cave... melting wax walls, pooling at the bottom of my skull..."

    jn "This moment, right here, before I faint, while I’m still awake enough to regret how I spent the night,"
    jn "feeling for sure that I’m just never going to pull it together, never going to become better at anything I care about,"
    jn "that it’s going to be like this forever, that I’m going to die alone, thinking...what...if..?"

    scene black with fade

    jn "And then...sleep takes me."
    jn "..."
    jn "I said, and then... sleep takes me."
    jn "..."
    jn "It takes me."
    jn "It takes me."
    jn "It’s supposed to take me."
    jn "Take me."
    jn "Take me."
    jn "Take me. Take me. Please just take me. I’ll worry about it all tomorrow. Please just take me. Please."
    jn "..."
    play music "audio/clouds.mp3"
    jn "God."
    jn "Dammit."
    jn "...how long has it been since I put the laptop away? 45 minutes?"
    jn "I feel very acutely, all of a sudden, that the wave of sleep has left me behind for another few hours."
    jn "Sigh..."

    menu:
        "Get up":
            jump sitbackup

        "Stay in bed.":
            jn "...No. The blue light will just keep me up..."
            jn "I just need to stay in bed..."
            jn "think about things..."
            # PLACEHOLDER glitched thoughts: swap in whatever text you want scrambled.
            jn "{glitch=0.7}hgfjdkslahgfjdkslaghfjdksl{/glitch}"
            jn "{glitch=0.85}mmnnnghhhhfjdkslfjdkslaaaa{/glitch}"
            jn "...."
            jn "I just don’t have it tonight."
            jn "...Alright, it’s okay Jack, it happens..."
            jump sitbackup


label sitbackup:
    # Music guard: clouds.mp3 carries on from latenight; if_changed means it
    # only (re)starts when something else was playing (Scene Select, loads).
    play music "audio/clouds.mp3" if_changed
    stop ambience fadeout 1.0
    jn "I sit back up. I grope under my bed and grab onto the still-warm laptop with my sweaty hands."
    jn "I go to a random video chat website. I use these websites when I can’t sleep."
    jn "My first match is with a middle-aged woman who doesn’t say much. I try to make her laugh, but I don’t think she even understood English."
    jn "I press the new chat button and am greeted by something obscene...right...this is what these random online chatrooms are known for..."
    jn "New chat, naked guy."
    jn "New chat, naked guy."
    jn "New chat, naked guy... Wow, that one had cat ears and a bra on... what kind of weird fantasy is he fulfilling?"
    jn "I guess I’ll switch to text mode... not really in the mood for being exposed at even more..."
    jn "I click the “New Text Chat” button."

    jump latenight_moegle


## Ch.1: the random chat (Moegle) -> the video call (Netverse) #################
## Chat commands are documented in moegle.rpy, call commands in netverse.rpy.

label latenight_moegle:
    # Music guard: clouds.mp3 keeps playing from sitbackup (if_changed), but
    # is forced on if the scene is reached any other way.
    play music "audio/clouds.mp3" if_changed
    stop ambience fadeout 1.0
    scene black with fade

    moegle time "05:41"
    moegle open
    pause 0.5
    moegle connect

    moegle stranger "Yo"
    moegle me "Hey lol"
    moegle stranger "Hi =) wassup"
    moegle me "nuthin much lol"
    moegle stranger "Wow"
    moegle stranger "how interesting"
    moegle me "I mean"
    moegle me "Whats actually up is"
    moegle me "i got tired of looking at naked people on video mode. I just switched to text mode lol"
    moegle me "You might be the first non-pervert I’ve talked to here today."
    moegle stranger "LOL who says im not one ?? I js noped out on the cam section too though"
    moegle stranger "I got tired of looking at *****"
    moegle stranger "But it looks like I have to text them now instead!!"
    moegle stranger ">:)"
    moegle me "Good one bro"
    moegle stranger "Thanx :P"
    moegle stranger "Wuz your name"
    moegle me "Jack"
    moegle stranger "I’m Emi"
    moegle me "Nicee to meetcha"
    moegle me "So what’s on your mind"
    moegle stranger "...besides naked people?"
    moegle stranger "Hmm"
    moegle stranger "nothing much"
    moegle stranger "I just can’t sleep dude"
    moegle me "Me neither"
    moegle time "05:44"
    moegle stranger "It’s the first day of school tomorrow. I always get insomnia before the first day." typing 3.0
    moegle me "Me too... wait, how old are you?"
    moegle stranger "I’m 21"
    moegle stranger "Creep ಠ_ಠ"
    moegle me "Lol chill I was just making sure you weren’t some middle schooler"
    moegle me "I’ve been in school about a week"
    moegle stranger "Are you in uni?"
    moegle me "Yeah"
    moegle stranger "Where"
    moegle me "[Technical School], baby"
    moegle stranger "Fr?"
    moegle stranger "I go to [Art School near technical school]"
    moegle me "wait, really?"

    jn "I look out my window."

    moegle me "I can literally see SCAD from my room..."
    moegle time "05:46"
    moegle stranger "Wow, we’re close"
    moegle stranger "Get away from me ಠ_ಠ"
    moegle stranger "Jkjk"
    moegle me "This is actually my first time talking to one of you art freaks"
    moegle stranger "Same here, nerd >:3"
    moegle stranger "Wanna voice call?" typing 2.0

    menu:
        "You’re a guy, aren’t you...":
            moegle me "You’re a guy, aren’t you..."
            moegle stranger "So what if I am? What, you only want to see my face if i’m actually a girl? Creep! >:(" typing 3.0
            moegle me "Haha hold on i was just joking"
            moegle stranger "Send the ID nerd"

        "yknow what, sure":
            moegle me "yknow what, sure"
            moegle stranger "Alright, my netverse is..."

    moegle error "TIMEOUT ERROR: You have lost connection to the moegle server."

    jn "..."
    jn "Are you serious?"
    jn "There’s no way that just happened!"
    jn "My internet just went out!"
    jn "..."
    jn "..."
    jn "Wait, now it’s back.."
    jn "But the chat’s been disconnected!!"
    jn "I spam the new chat button."

    moegle time "05:47"
    moegle newchat
    moegle me "Emi?"
    moegle stranger "Hello"
    moegle stranger "Uh. No."

    moegle newchat
    moegle stranger "Erm shawty asl???"
    moegle me "Emi?"
    moegle stranger "Is that your name? Hello cutie"

    moegle newchat
    moegle me "Yo Emi it’s jack"
    moegle stranger "Oh my gosh jack!! Yay!!!"
    moegle stranger "just kidding"
    moegle disconnect

    jn "I frantically search for the person I was talking to, but the odds of me matching into her again must be astronomical at this point..."

    moegle time "05:50"
    moegle newchat
    jn "...click."
    moegle newchat
    jn "...click."
    moegle newchat
    jn "...click."

    jn "Dang..."
    jn "She seemed kind of cool."

    moegle newchat
    jn "...click.."
    moegle newchat
    jn "...click..."

    jn "I can feel my hope waning..."
    jn "..."
    jn "But then..."

    moegle time "05:53"
    moegle newchat
    jn "click."

    moegle me "Emi?"
    moegle stranger "Uh"
    moegle stranger "wtf o_0"
    moegle stranger "wassup...?"
    moegle stranger "Wait"
    moegle stranger "Jack?"
    moegle me "Yo"
    moegle me "Emi"
    moegle me "My internet went out"
    moegle stranger "Oooohhhhhhh"
    moegle stranger "Okay okay lemme give you my netverse ID" typing 2.5

    jn "We exchange our IDs for a more stable chat service. She adds me as a friend and I accept."
    jn "A call alert pops up, and I pick it up."

    ## The video call ###########################################################
    netverse ring "Emi"

    jn "A dark face lit up with pops on my screen. It takes me a while before I realize that the face is my own."
    jn "Then I realize that this is a video call, and Emi can see what I’m seeing right now."

    emi "Oh shit, sorry!"
    jn "I hear a giggling voice from my earbuds."
    j "Did you do that on purpose!?"
    emi "No!"
    jn "She’s still giggling."
    j "What the hell..."

    netverse mycam off
    jn "I disable my video camera."

    emi "Hahahaha!"
    j "Stop laughing!"

    jn "She saw what I looked like. That’s pretty embarrassing. I’m definitely not at my best right now, visually."

    j "Shouldn’t your camera have come on, too!?"

    stop music fadeout 3.0
    emi "Okay, okay, just hold on..."
    window hide
    pause 2.5

    netverse theircam on
    play audio "audio/EmiChime.ogg"
    # Let the whole chime play over her reveal before any text appears.
    # A click skips ahead (the chime keeps playing underneath).
    $ renpy.pause(EMI_CHIME_SECONDS)

    jn "Then her camera turns on, and I see a new face pop on my screen."
    jn "It’s dark, but my chat buddy looks like a pretty normal girl..."
    jn "Something’s going on here..."

    j "I really am talking to a predator, aren’t I? Is this an AI video filter?"
    emi "No, I’m real!"
    j "Prove it... do something weird."

    jn "The figure on the other side of the screen puts a spoon on her head."
    netverse prop spoon
    emi "LOOK! I’m FREAKIN REAL!!"

    jn "Then, she shakes the camera and throws her hands out threateningly."
    netverse chaos on
    emi "CHAOS MOTION ARHGAHAHA"
    netverse chaos off
    netverse prop none

    j "Alright, I believe you!"
    emi "{i}*giggles*{/i} Okay, now it’s your turn!"
    j "What? Wait..."
    emi "Turn your camera back on, and draw something on your face!"
    j "No."
    emi "But it’s your turn to prove you’re real! Come on!"
    j "There’s way more need for me to check if you were real than the other way around."
    emi "Booo"
    j "That’s just true"
    emi "How’z that"
    j "There are so many predators pretending to be girls online, trying to trick young men like me into showing...you know...my treasure... and then blackmailing me with it."
    j "I should know. It’s happened to me so many times before..."
    emi "Does that mean you’re gonna whip it out on me!? This soon!? I think YOU’RE the predator!"
    j "Maybe I am... You really should be more careful... The internet has always been dominated by the forces of male lust..."

    jn "(did I actually just say that?)"

    emi "..."
    emi "PFFT"
    emi "Why did you get so ominous just then!?"
    emi "You’re right though, I was going to blackmail you eventually."

    netverse focus on
    jn "There’s a bit of a pause, which gives me more time to look at my chat buddy."
    jn "Her blonde hair, sharp teeth, and saucer-like green eyes flash in the darkness."
    jn "..."
    netverse focus off
    emi "um, hello?"
    jn "Oh shit, I really zoned out there."

    j "Sorry, I think I’m getting a little sleepy."
    emi "It’s only 6AM!"
    j "Don’t you have class tomorrow?"
    emi "I’m only on because I... can’t... sleep."
    jn "She yawns."
    emi "Damn, you’re contagious..."
    j "Okay, one of us has to draw the line in the sand. I’m going to close my computer now, and go to bed."
    emi "Aww"
    j "It was cool meeting you though. I didn’t think I’d meet another student tonight..."

    netverse doze
    jn "Oop, it looks like Emi has already fallen asleep."
    jn "I sigh and close my laptop. It goes back under the bed..."

    netverse hangup
    scene black with Dissolve(1.5)

    jn "Well..."
    jn "I pass out within a few minutes of closing my eyes..."

    pause 2.0
    return
