
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Medical Store | Admin Login</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <style>
            * {
                box-sizing: border-box;
            }

            body {
                margin: 0;
                min-height: 100vh;
                font-family: Arial, sans-serif;
                background:
                    linear-gradient(rgba(0,70,85,0.25),
                    rgba(0,70,85,0.35)),
                    url('/static/IMG_18fe2202-6493-4df1-9823-2f327f482ea2.jpg');
                background-size: cover;
                background-position: center;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 20px;
            }

            .login-box {
                width: 100%;
                max-width: 420px;
                padding: 40px 30px;
                background: rgba(255,255,255,0.90);
                backdrop-filter: blur(12px);
                border-radius: 22px;
                text-align: center;
                box-shadow: 0 15px 45px rgba(0,50,60,0.2);
            }

            .logo {
                font-size: 48px;
                margin-bottom: 10px;
            }

            h1 {
                color: #087e8b;
                margin-bottom: 8px;
            }

            .subtitle {
                color: #61777b;
                margin-bottom: 30px;
            }

            .input-box {
                text-align: left;
                margin-bottom: 18px;
            }

            label {
                display: block;
                color: #34545a;
                margin-bottom: 8px;
                font-weight: bold;
            }

            input {
                width: 100%;
                padding: 14px;
                border: 1px solid #cbdfe0;
                border-radius: 10px;
                font-size: 15px;
            }

            input:focus {
                outline: 2px solid #087e8b;
            }

            button {
                width: 100%;
                padding: 15px;
                background: #087e8b;
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 16px;
                font-weight: bold;
                margin-top: 10px;
            }

            button:hover {
                background: #05616b;
            }

            .footer {
                color: #71888b;
                font-size: 12px;
                margin-top: 25px;
            }
        </style>
    </head>

    <body>

        <div class="login-box">

            <div class="logo">💊</div>

            <h1>Medical Store</h1>

            <p class="subtitle">
                Inventory Management System
            </p>

            <form>
                <div class="input-box">
                    <label>Username</label>
                    <input type="text"
                    placeholder="Enter your username" required>
                </div>

                <div class="input-box">
                    <label>Password</label>
                    <input type="password"
                    placeholder="Enter your password" required>
                </div>

                <button type="submit">Admin Login</button>
            </form>

            <p class="footer">
                © 2026 Medical Store Management System
            </p>

        </div>

    </body>
    </html>
    """


