from flask import Flask, render_template, request


app = Flask(__name__, template_folder='template')


@app.route('/english')

def english():
    value = "Hello World"
    result = "Nice to meet you"
    return render_template(template_name_or_list = 'english.html', myvalue = value, myresult = result)

@app.route('/spanish')
def spanish():
    value_es = "Hola Mundo" 
    result_es = "Mucho Gusto"
    return render_template(template_name_or_list = 'spanish.html', myvalue = value_es, myresult = result_es)

@app.route('/tamil')
def tamil():
    value_ta = "நமஸ்காரம்"
    result_ta = "வணக்கம்"
    return render_template(template_name_or_list = 'tamil.html', myvalue = value_ta, myresult = result_ta)
 

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)

    
