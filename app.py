from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return '''
    <html>
    <head>
        <style>
            body {
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                background-color: #1a1a2e;
                font-family: Arial, sans-serif;
            }
            .container {
                text-align: center;
                color: white;
            }
            h1 {
                font-size: 48px;
                color: #e94560;
            }
            p {
                font-size: 20px;
                color: #a8a8b3;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Hello from Docker!</h1>
            <p>Containerized Flask App — Deployed on Railway</p>
        </div>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

