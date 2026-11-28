import pyttsx3
engine = pyttsx3.init()

# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

engine.say("Heyy I'm Reetesh Bhai, Welcome to my world of coding. Let's explore the magic of programming together. Get ready for an exciting journey filled with creativity and innovation. Let's dive in and make some amazing things happen!")
engine.runAndWait()