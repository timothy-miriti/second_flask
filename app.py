# from flask import Flask

# app=Flask(__name__)

# @app.route('/')
# def hello():
#     return 



# from flask import Flask, render_template,jsonify
# import requests

# app = Flask(__name__)

# @app.route('/')
# def hello(photo_id=None):
#     req=requests.get('https://jsonplaceholder.typicode.com/photos')

#     # print(req.json())

    
#     return render_template("index.html", photos=req.json())

#     # return render_template('index.html', jsonify(data=req.json()))

# @app.route('/user/<name>')
# def show_name(name):
#     return f'Hello, {name}!'

# @app.route('/user/<name>/<int:age>')
# def show_name_age(name, age):
#     return f'Hello, {name}! You are {age} years old.'

# @app.route('/about')
# def about():
#     return render_template('about.html')

# if __name__ == '__main__':
#     app.run(debug=True)








# from flask import Flask

# app = Flask(__name__)

# @app.route('/print/<message>')
# def print_message(message):
#     return f"<h1>{message}</h1>"

# @app.route('/count/<int:num>')
# def count(num):
#     return "<br>".join(str(n) for n in range(num + 1))

# @app.route('/math/<int:num1>/<operation>/<int:num2>')
# def math(num1, operation, num2):
#     if operation == '+':
#         result = num1 + num2
#     elif operation == '-':
#         result = num1 - num2
#     elif operation == '*':
#         result = num1 * num2
#     elif operation == '%':
#         result = num1 % num2
#     else:
#         return "Unsupported operation", 400
#     return f"<h1>{num1} {operation} {num2} = {result}</h1>" 

# if __name__ == '__main__':
#     app.run(debug=True)



# from flask import Flask, render_template, jsonify, request
# import requests

# app = Flask(__name__)

# @app.route('/')
# def hello():
#     req = requests.get('https://jsonplaceholder.typicode.com/photos')
#     # print(req.json())
#     # return jsonify(data=req.json())
#     return "<br>".join(str(n) for n in range(data=req.json())) if request.args.get('format') == 'json' else render_template('index.html', data=req.json())
#     # "<br>".join(str(n) for n in range(num + 1))
# @app.route('/user/<name>')
# def show_name(name):
#     return f'Hello, {name}!'

# @app.route('/user/<name>/<int:age>')
# def show_name_age(name, age):
#     return f'Hello, {name}! You are {age} years old.'

# @app.route('/about')
# def about():
#     return render_template('about.html')

# if __name__ == '__main__':
#     app.run(debug=True)




from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    age_data = None
    name = None

    if request.method == 'POST':
        name = request.form.get('username')
        
        # 1. Define the API URL
        api_url = f"https://api.agify.io?name={name}"
        
        try:
            # 2. Send the request to the API
            response = requests.get(api_url)
            
            # 3. Convert the response to a Python dictionary (JSON)
            age_data = response.json()  # Looks like: {"name": "Michael", "age": 62, "count": 29822}
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data: {e}")
            age_data = {"error": "Could not retrieve data."}

    return render_template('index.html', data=age_data, name=name)

if __name__ == '__main__':
    app.run(debug=True)
