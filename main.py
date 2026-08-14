import flask
import psycopg2


app = flask.Flask(__name__)
conn_params = {
    "dbname": "mydatabase",
    "user": "postgres",
    "password": "1qaz2wsx",
    "host": "193.164.18.192",
    "port": "5432"
}

connection = psycopg2.connect(**conn_params)

@app.route('/')
def index():
    return flask.render_template('index.html')

@app.route('/login')
def login():
    return flask.render_template('login.html')

@app.route('/register')
def register():
    return flask.render_template('registration.html')


if __name__ == '__main__':
    app.run(debug=True)