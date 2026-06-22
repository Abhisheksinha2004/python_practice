
import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import wikipedia
import sys
my_engine = pyttsx3.init()

def setup_voice():
    all_voices = my_engine.getProperty('voices')
    
    # switching to second voice if available
    if len(all_voices) > 1:
        my_engine.setProperty('voice', all_voices[1].id)
    
    # 165 words per minute, clear and natural
    my_engine.setProperty('rate', 165)
    my_engine.setProperty('volume', 1.0)


# speaks out any message given to it
def say_out_loud(message):
    print("Assistant says:", message)
    my_engine.say(message)
    my_engine.runAndWait()
    
    my_engine.stop()


# listens through mic and returns what i said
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
        
        return ""
    
    except sr.RequestError:
        
        print("Could not connect. Please check internet.")
        return ""



def give_time():
    right_now = datetime.datetime.now()
    formatted_time = right_now.strftime("%I:%M %p")
    say_out_loud("The time right now is " + formatted_time)


# speaks out todays date
def give_date():
    right_now = datetime.datetime.now()
    formatted_date = right_now.strftime("%A, %B %d %Y")
    say_out_loud("Today is " + formatted_date)


# opens google search for given topic
def do_google_search(search_term):
    say_out_loud("Sure, searching that for you")
    google_url = "https://www.google.com/search?q=" + search_term.replace(" ", "+")
    webbrowser.open(google_url)


# fetches and speaks a short wikipedia summary
def do_wiki_search(search_term):
    say_out_loud("Looking that up on wikipedia")
    try:
        wiki_result = wikipedia.summary(search_term, sentences=2)
        say_out_loud(wiki_result)
    
    except wikipedia.exceptions.DisambiguationError:
        say_out_loud("Multiple results found. Can you be more specific?")
    
    except wikipedia.exceptions.PageError:
        say_out_loud("Sorry, nothing found on Wikipedia for that.")


# common phrases and their replies
simple_replies = {
    "hello"             : "Hey! How can I help you?",
    "hi"                : "Hi there! What do you need?",
    "how are you"       : "I am doing great, thanks for asking!",
    "what is your name" : "I am a voice assistant built for OASIS Infobyte internship.",
    "who made you"      : "I was built by an intern at OASIS Infobyte using Python.",
    "what can you do"   : "I can tell you the time, date, and search Google or Wikipedia.",
    "thank you"         : "No problem at all!",
    "thanks"            : "Happy to help!",
    "bye"               : "Goodbye! Have a nice day!",
    "goodbye"           : "See you later!",
}



def check_simple_replies(user_input):
    for each_key in simple_replies:
        if each_key in user_input:
            return simple_replies[each_key]
    return None



def handle_command(user_input):

    # nothing heard
    if not user_input:
        say_out_loud("I did not catch that, please say it again")
        return True

    # exit words
    exit_words = ["bye", "goodbye", "exit", "quit", "stop"]
    for word in exit_words:
        if word in user_input:
            say_out_loud("Alright, goodbye!")
            return False

    # check preset replies
    matched_reply = check_simple_replies(user_input)
    if matched_reply:
        say_out_loud(matched_reply)
        return True

    # time request
    if "time" in user_input:
        give_time()
        return True

    # date request
    if "date" in user_input or "today" in user_input or "day" in user_input:
        give_date()
        return True

    # wikipedia search
    if "wikipedia" in user_input or "who is" in user_input or "what is" in user_input:
        just_the_topic = user_input.replace("wikipedia", "")
        just_the_topic = just_the_topic.replace("who is", "")
        just_the_topic = just_the_topic.replace("what is", "")
        just_the_topic = just_the_topic.strip()
        
        if just_the_topic:
            do_wiki_search(just_the_topic)
        else:
            say_out_loud("What do you want me to look up?")
        return True

    # google search
    if "search" in user_input or "google" in user_input or "find" in user_input:
        just_the_topic = user_input.replace("search", "")
        just_the_topic = just_the_topic.replace("google", "")
        just_the_topic = just_the_topic.replace("find", "")
        just_the_topic = just_the_topic.strip()
        
        if just_the_topic:
            do_google_search(just_the_topic)
        else:
            say_out_loud("What should I search for?")
        return True

    # fallback google search
    say_out_loud("Not sure about that, let me google it for you")
    do_google_search(user_input)
    return True


# program starts here
def main():
    setup_voice()
    
    print("------------------------------------------")
    print("   Voice Assistant - OASIS Infobyte")
    print("------------------------------------------")
    
    say_out_loud("Hello! I am ready. You can ask me anything.")

    while True:
        try:
            user_input = hear_me()
            keep_going = handle_command(user_input)
            
            if not keep_going:
                break
                
        except KeyboardInterrupt:
            say_out_loud("Stopping now. Goodbye!")
            sys.exit(0)


if __name__ == "__main__":
    main()