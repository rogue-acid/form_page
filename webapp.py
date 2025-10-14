from flask import Flask, url_for, render_template, request
import random

app = Flask(__name__) #__name__ = "__main__" if this is the file that was run.  Otherwise, it is the name of the file (ex. webapp)

@app.route("/")
def render_main():
    return render_template('home.html')


@app.route("/p1")
def render_page1():
    return render_template('page1.html')


@app.route("/response")
def render_response():
    
    nums = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
    nums_letters = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    nums_letters_special_characters = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z", "*", "%", "$", "#", "!", "^"]
    nums_special_characters = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "*", "%", "$", "#", "!", "^"]
    
    password_length = request.args['length']
    special_characters = "special_characters" in request.args
    letters = "letters" in request.args
    
    password = ""
    
    for i in range(int(password_length)):
        if not special_characters and not letters:
            password += random.choice(nums)
        elif not special_characters and letters:
            password += random.choice(nums_letters)
        elif special_characters and not letters:
            password += random.choice(nums_special_characters)
        elif special_characters and letters:
            password += random.choice(nums_letters_special_characters)

    
    reply1 = password
    return render_template('response.html', response1 = reply1)

@app.route("/response2")
def render_response2():
    sentence = request.args['sentence'].split()
    mnemonic_sentence = ""
    
    for word in sentence:
        
        if not word.isalpha() and word.isalnum() and not word.isdigit():
            mnemonic_sentence += word
        elif not word.isalnum():
            mnemonic_sentence += word
        elif word.isalpha():
            mnemonic_sentence += word[0].capitalize()
        elif word.isdigit():
             mnemonic_sentence += word
        
        
            
            
    
    
    reply2 = mnemonic_sentence
    return render_template('response2.html', response2 = reply2)
    
if __name__=="__main__":
    app.run(debug=True)