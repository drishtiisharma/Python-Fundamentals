'''
3. Install an external module and use it to perform an operation of your interest.
'''

try:
    import pyttsx3
    engine =  pyttsx3.init()
    engine.say("wow, this is great")
    engine.runAndWait()
except ModuleNotFoundError:
    print("TTS not found")
