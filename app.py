from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html',lang="python",numbers=[1,2,3,4,5])

@app.route('/about')
def about():
    print(request.args)
    print(request.args['name'])
    print(request.args.get('age'))
    return render_template('about.html')

@app.route('/contact/<int:id>')
def contact(id):
    print(id)
    return render_template('contact.html')


def menu():
    pass










if __name__ == "__main__":
    app.run(port=5000,debug=True)