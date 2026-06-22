
import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import wikipedia
import sys


# this function sets up the speaking part 
def start_speaking():
    my_engine = pyttsx3.init()
    
    # getting all voices available on my system
    all_voices = my_engine.getProperty('voices')
    
    # i prefer the second voice, it sounds better
    # but only switching if there are more than one voice installed
    if len(all_voices) > 1:
        my_engine.setProperty('voice', all_voices[1].id)
    
    # 170 words per minute feels natural to me
    my_engine.setProperty('rate', 170)
    my_engine.setProperty('volume', 1.0)
    
    return my_engine


# whenever assistant has to say something, this function is called
def say_out_loud(my_engine, message):
    print("Assistant says:", message)
    my_engine.say(message)
    my_engine.runAndWait()


# this function listens to what i am saying through mic
def hear_me():
    listener = sr.Recognizer()
    
    
    listener.pause_threshold = 1
    listener.energy_threshold = 300

    with sr.Microphone() as my_mic:
        print("\nListening... go ahead and speak")
        
        
        listener.adjust_for_ambient_noise(my_mic, duration=0.5)
        
        try:
            
            captured_audio = listener.listen(my_mic, timeout=5, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            
            return ""

    try:
        
        what_i_said = listener.recognize_google(captured_audio, language='en-in')
        print("You said:", what_i_said)
        return what_i_said.lower()
    
    except sr.UnknownValueError:
        # google could not understand what was sa
        return ""
    
    except sr.RequestError:
        # no internet or google api issue
        print("Could not connect. Please check internet.")
        return ""


# tells the current time
def give_time(my_engine):
    right_now = datetime.datetime.now()
    # formatting time like 03:45 PM
    formatted_time = right_now.strftime("%I:%M %p")
    say_out_loud(my_engine, "The time right now is " + formatted_time)


# tells today's date
def give_date(my_engine):
    right_now = datetime.datetime.now()
    # formatting like Wednesday, March 18 2026
    formatted_date = right_now.strftime("%A, %B %d %Y")
    say_out_loud(my_engine, "Today is " + formatted_date)


# opens google search in browser
def do_google_search(my_engine, search_term):
    say_out_loud(my_engine, "Sure, let me search that for you")
    # replacing spaces with + because that is how google urls work
    google_url = "https://www.google.com/search?q=" + search_term.replace(" ", "+")
    webbrowser.open(google_url)


# searches wikipedia and reads out a short summary
def do_wiki_search(my_engine, search_term):
    say_out_loud(my_engine, "Looking that up on wikipedia")
    try:
        # getting only 2 sentences so it doesnt go on forever
        wiki_result = wikipedia.summary(search_term, sentences=2)
        say_out_loud(my_engine, wiki_result)
    
    except wikipedia.exceptions.DisambiguationError:
        say_out_loud(my_engine, "I found multiple results. Can you be more specific?")
    
    except wikipedia.exceptions.PageError:
        say_out_loud(my_engine, "Sorry I could not find anything for that on Wikipedia")


# these are simple fixed replies for common things people say
simple_replies = {
    "hello"             : "Hey! How can I help you?",
    "hi"                : "Hi! What do you need?",
    "how are you"       : "I am doing great, thanks for asking!",
    "what is your name" : "I am a voice assistant made during my OASIS Infobyte internship.",
    "who made you"      : "I was made by an intern at OASIS Infobyte using Python.",
    "what can you do"   : "I can tell you the time, date, search Google and Wikipedia for you.",
    "thank you"         : "No problem at all!",
    "thanks"            : "Happy to help!",
    "bye"               : "Goodbye! Have a nice day!",
    "goodbye"           : "See you later!",
}


# checks if user said something that matches my simple replies
def check_simple_replies(user_input):
    for each_key in simple_replies:
        if each_key in user_input:
            return simple_replies[each_key]
    # nothing matched so return None
    return None


# this is the main function that decides what to do based on what user said
def handle_command(my_engine, user_input):

    # if nothing was heard just ask again
    if not user_input:
        say_out_loud(my_engine, "I did not catch that, say it again please")
        return True

    # checking if user wants to quit
    exit_words = ["bye", "goodbye", "exit", "quit", "stop"]
    for word in exit_words:
        if word in user_input:
            say_out_loud(my_engine, "Alright, goodbye!")
            return False

    # checking simple replies first
    matched_reply = check_simple_replies(user_input)
    if matched_reply:
        say_out_loud(my_engine, matched_reply)
        return True

    # checking if user asked for time
    if "time" in user_input:
        give_time(my_engine)
        return True

    # checking if user asked for date
    if "date" in user_input or "today" in user_input or "day" in user_input:
        give_date(my_engine)
        return True

    # checking if user wants to search wikipedia
    if "wikipedia" in user_input or "who is" in user_input or "what is" in user_input:
        # removing the trigger words to get just the topic
        just_the_topic = user_input.replace("wikipedia", "")
        just_the_topic = just_the_topic.replace("who is", "")
        just_the_topic = just_the_topic.replace("what is", "")
        just_the_topic = just_the_topic.strip()
        
        if just_the_topic:
            do_wiki_search(my_engine, just_the_topic)
        else:
            say_out_loud(my_engine, "What exactly do you want me to look up?")
        return True

    # checking if user wants a google search
    if "search" in user_input or "google" in user_input or "find" in user_input:
        just_the_topic = user_input.replace("search", "")
        just_the_topic = just_the_topic.replace("google", "")
        just_the_topic = just_the_topic.replace("find", "")
        just_the_topic = just_the_topic.strip()
        
        if just_the_topic:
            do_google_search(my_engine, just_the_topic)
        else:
            say_out_loud(my_engine, "What should I search for?")
        return True

    # if nothing matched above, just google it anyway
    say_out_loud(my_engine, "I am not sure about that, but let me google it for you")
    do_google_search(my_engine, user_input)
    return True


# starting point of the program
def main():
    my_engine = start_speaking()
    
    print("------------------------------------------")
    print("   Voice Assistant - OASIS Infobyte")
    print("------------------------------------------")
    
    say_out_loud(my_engine, "Hello! I am ready. You can ask me anything.")

    # keep running until user says bye or exit
    while True:
        try:
            user_input = hear_me()
            keep_going = handle_command(my_engine, user_input)
            
            if not keep_going:
                break
                
        except KeyboardInterrupt:
            say_out_loud(my_engine, "Stopping now. Goodbye!")
            sys.exit(0)


# this makes sure main() only runs when we directly run this file
if __name__ == "__main__":
    main()