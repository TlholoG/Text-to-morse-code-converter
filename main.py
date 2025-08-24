from MorseCode import alphabet
from turtle import Screen, Turtle


def transform_sentence(sentence):
    upper_sentence = sentence.upper()
    morse_sentence = ""
    for character in upper_sentence:
        if character in alphabet:
            morse_sentence = morse_sentence + "|" + alphabet[character]

    return morse_sentence


screen = Screen()
screen.setup(width=500, height=400)
pen = Turtle()
pen.penup()
pen.goto(-200, 180)
pen.pendown()

sentence_input = screen.textinput(title="Morse Code", prompt="Type Sentence to be translated to Morse Code ")
morse_code = transform_sentence(sentence_input)

pen.write(morse_code, font=("Arial", 16, "bold"))
pen.hideturtle()
print(morse_code)
screen.mainloop()