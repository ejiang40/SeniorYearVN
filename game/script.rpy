# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character(None)

define jn = Character(None)
define n = Character(None, kind=nvl)

define j = Character("Jack")

define l = Character("Lucien")

define emi = Character("Emi")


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
    n "Pitter… Patter … Pitter …Patter..."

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
    e "The sun is setting… it dyes the clouds pink in the hazy orange sky above me."

    e "People pass by around me… they’re also on their way home."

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
    play music "audio/ambient.ogg" loop
    # Half-asleep brain noise: the glitch calms down as Jack comes to.
    jn "{glitch=0.9}FlghfshgjfkhajkjgkGkkgkfhkajH{/glitch}"
    jn "{glitch=0.75}hkgkgjfhahsgdhkahshskaslskshsh{/glitch}"
    jn "{glitch=0.6}grjfkdkajsjslslshdhjsajshsjskssh{/glitch}"
    jn "{glitch=0.35}bdhnb{/glitch}"
    jn "{glitch=0.15}bdm.{/glitch}"

    jn "What time is it?"

    jn "..."
    jn "4 AM."
    scene bg room_night_lit with fade

    jn "I had a good day today."
    jn "It was my first good day in a long time."

    jn "I went to class."
    jn "I talked to people there."
    jn "I studied."
    jn "I went on a jog."
    jn "I practiced piano at the student center."

    jn "I did everything I wanted to do today."
    pause 1.0
    jn "Then I got home."

    jn "..."

    jn "Did you know that the most important part of our brain's health..."

    jn "is our sleep?"

    jn "In fact, they've done studies. You basically can't learn anything new if you don't get enough sleep."

    jn "You can't get better at anything if you don't sleep at least a little."
    pause 1.0
    jn "In other words, you can't escape your miserable incompetence at everything you care about if you don't sleep."
    pause 1.0

    jn "My friend's voice responds from the other side of the screen."

    l "Every night you say this, Jack."

    l "And every night, you're the one begging us to stay awake at the end…"

    jn "Lucien goes back to playing online games with Tommy."
    
    jn "I look at Lucien's face in the video call window."
    jn "The twisted look in his eyes would creep me out more if I didn't see it basically every night at this point."
    jn "The eyes, transfixed by the flashing and gunfire on his screen. A light thread of drool spindling down the corner of his mouth. And he's…. happy. Happy that he gets to do this every night."
    jn "Maybe I'm happy right now too."

    jn "Happy to be able to stay up like this again. Watching my friends fry their brains. Talking with them about nothing until 4 in the morning. I might be ruining my life with this degenerate routine, but"
    jn "if I really hated it… wouldn’t I stop?"

    scene bg room_night_lit with fade

    jn "The sun starts peeking out my window."

    l "Alright, I have to get up early tommorow. Good night, Jack."

    j "What? Wai-"

    jn "He leaves our voice call. Tommy follows without even saying bye."

    jn "..."
    stop music fadeout 3.0
    jn "Every call must end eventually."

    jn "All the dumb laughs disappear, and you’re left with nothing but your lonely, addled thoughts…"

    jn "Now I have to close my laptop, slide it off the bed, under it so I don’t step on it in the morning (never again), close my twitching eyes, pull the blanket over me, and lay down."

    jn "Augh… I can feel it… the hollow cave behind my eyes."

    jn "The dark, hollow cave… melting wax walls, pooling at the bottom of my skull…"

    jn "This moment, right here, before I faint, while I’m still awake enough to regret how I spent the night,"

    jn "feeling for sure that I’m just never going to pull it together, never going to become better at anything I care about,"

    jn "that it’s going to be like this forever, that I’m going to die alone, thinking…what...if..?"

    scene black with fade

    jn "And then…sleep takes me."

    jn "…"

    jn "I said, and then… sleep takes me."
 
    jn "..."
    
    jn "It takes me."

    jn "It takes me."

    jn "It's supposed to take me."

    jn "Take me."

    jn "Take me."

    jn "Take me. Take me. Please just take me. I’ll worry about it all tomorrow. Please just take me. Please."
    play music "audio/clouds.mp3"
    jn "…God."

    jn "Dammit."

    jn "…how long has it been since I put the laptop away? 45 minutes?"

    jn "I feel very acutely, all of a sudden, that the wave of sleep has left me behind for another few hours."

    jn "Sigh…"
    
    jn "I sit back up. I grope under my bed and grab onto the still-warm laptop with my sweaty hands."

    jn "I go to a random video chat website. I use these websites when I can’t sleep."

    jn "I press the new chat button and am greeted by something obscene…right…this is what these random online chatrooms are known for…"

    jn "New chat, naked guy."

    jn "New chat, naked guy."

    jn "New chat, naked guy… Wow, that one had cat ears and a bra on… what kind of weird fantasy is he fulfilling?"

    jn "I guess I’ll switch to text mode… not really in the mood for looking at those gross things…"

    jn "I click the “New Text Chat” button."

    jump latenight_moegle


## Ch.1: the random chat (Moegle) ##############################################
## SETUP / PLACEHOLDER: the chat lines below only demo the system. Replace
## them with the real scene. See moegle.rpy for every command.

label latenight_moegle:
    stop music fadeout 2.0
    scene black with fade

    moegle time "05:41"
    moegle open
    pause 0.5
    moegle connect

    moegle stranger "hi"

    menu:
        "hey":
            moegle me "hey"
        "...its almost 6am":
            moegle me "...its almost 6am"

    moegle stranger "cant sleep either huh" typing 2.5

    moegle me "no"
    moegle me "youre not naked are you"

    moegle stranger "lol no"
    moegle stranger "im on the roof of my dorm watching the sky get lighter"

    jn "...The roof?"

    moegle time "05:43"
    moegle disconnect

    moegle close
    return
