# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("")




# The game starts here.
label start:
    stop music fadeout 1.0
    play music "audio/Sunset.wav" loop
    play ambience "<loop 20>cityambience.mp3" volume 0.2

    pause 2.0
    scene bg city_street4_ni with fade
    

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.


    # These display lines of dialogue.

    e "...just walking."

    show crowd with fade
    e "I'm in a crowd of office workers on their way home. Tired faces pass me by, left and right."

    e "Nothing’s really on my mind. I’m just walking home. "

    e "The people passing by light cigarettes."

    e "Their faces relax as they blow smoke out of their mouths."

    e "I see a couple leaning against a railing, smiling tiredly alongside each other."

    e "They light each other’s cigarettes and have the same relieved look about their eyes."

    e "...you know, it’s always nice to look at everybody passing by."

    e "It's the best part of walking home alone."

    e "The girl smiles at something the guy points at with his cigarette. Then, they both start laughing."

    e "For a moment, I try to imagine what they’re talking about."

    e "Then I stop thinking about it. "

    e "They’re an ordinary couple, and I was just trying to imagine something while I was walking, after all."

    e "Walking home..."

    e "Walking past the same faces and buildings I do every day."

    e "..."
    
    e "Maybe something interesting will happen on my way home."

    e "Maybe..."

    e "…"
    e "Because, you know... nothing has really happened to me all day..."
    e "I keep walking."
    e "I keep walking."


    e "I keep walking."
    hide crowd with fade
    pause 1.0
    e "As I was walking, a few faces to my left, he walked by me, though I didn’t know it at the time."
    show sprite jacksil with fade
    pause 2.0
    e "He walked all the way past."
    e "He walked away from the tall buildings."
    e "He walked and disappeared into the rest of the crowd."
    hide sprite jacksil with fade

    pause 2.0

    e "...On that day, he was just another blank face passing me by."
    e "But we would meet again."
    e "And again."
    e "And again."
    e "Until finally, I felt that maybe I could understand who he was."
    e "Maybe."
    e "Maybe."
    e "Maybe..."

    pause 3.5

    scene white with dissolve


    return
