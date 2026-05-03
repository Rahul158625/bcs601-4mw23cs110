from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
    <head>
        <style>
            body {
                background-color: #f2f2f2;
                font-family: Arial;
                text-align: center;
            }
            .box {
                margin: 100px auto;
                padding: 20px;
                background: white;
                width: 300px;
                border-radius: 10px;
                box-shadow: 0px 0px 10px gray;
            }
            input {
                margin: 10px;
                padding: 8px;
                width: 80%;
            }
            button {
                padding: 10px;
                background-color: blue;
                color: white;
                border: none;
                border-radius: 5px;
            }
        </style>
    </head>
    <body>
        <div class="box">
            <h2>Simple Calculator</h2>
            <form action="/result" method="post">
                <input type="number" name="n1" placeholder="Enter Number 1"><br>
                <input type="number" name="n2" placeholder="Enter Number 2"><br>
                <button type="submit">Calculate</button>
            </form>
        </div>
    </body>
    </html>
    '''

@app.route('/result', methods=['POST'])
def result():
    n1 = int(request.form['n1'])
    n2 = int(request.form['n2'])

    add = n1 + n2
    sub = n1 - n2
    mul = n1 * n2

    return f'''
    <html>
    <body style="text-align:center; font-family:Arial;">
        <h2>Results</h2>
        Addition: {add}<br>
        Subtraction: {sub}<br>
        Multiplication: {mul}<br><br>
        <a href="/">Go Back</a>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
