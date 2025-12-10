from flask import Flask, request, Response, session, redirect, url_for


app = Flask(__name__)
app.secret_key = "supersecret"


#homepage login page
@app.route('/', methods=["GET", "POST"])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username == 'admin' and password == '123':
            session['user'] = username # store in session
            return redirect(url_for("welcome"))
        else:
            return Response("In-valid credentials. Try again", mimetype="text/html") # default is test/html
    return '''
        <h2>Login Page</h2>
        <form method="post">
            Username: <input type="text" name="username"><br>
            Password: <input type="text" name="password"><br>
            <input type="submit" value="Login">
        </form>
    '''


# Welcome page after login
@app.route('/welcome')
def welcome():
    if "user" in session:
        return f'''
            <h2>Welcome, {session["user"]}!</h2>
            <a href={url_for('logout')}>Logout</a>
        '''
    return redirect(url_for("login"))


#logout route

@app.route('/logout')
def logout():
    session.pop("user", None)
    return redirect(url_for('login'))