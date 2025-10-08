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
    color = request.args['color'] 
    num = int(request.args['num'])
   
    reply1 = str(num) + color
    return render_template('response.html', response1 = reply1)

@app.route("/response2")
def render_response2():
    sentence = request.args['sentence'] 
    while loop == true:
        white_space_index = sentence.find(' ')
        if white_space_index == -1:
            break;
        elif 
    
    
    #mnemonic_sentence = sentence.slice
    reply2 = sentence
    return render_template('response2.html', response2 = reply2)
    
if __name__=="__main__":
    app.run(debug=True)