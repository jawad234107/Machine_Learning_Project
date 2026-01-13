# # import necessary libraries for the server
# from flask import Flask, request, jsonify
# from sklearn import utils

# # using Flask to create a simple web server
# app = Flask(__name__)# create an instance of the Flask class
# @app.route('/hello')# this is the endpoint for the hello function 

# # the hello function returns a simple string
# def hello():
#     return "hi"

# # endpoint to handle POST requests with JSON data
# if __name__ == "__main__":
#     app.run(port=5000)


from flask import Flask, request, jsonify
# from sklearn import utils

import util2  # Import your own utils.py module, not sklearn.utils
app = Flask(__name__)
@app.route('/classify_image', methods=['GET','POST'])

def classify_image():
    image_data = request.form['image_data']
    response = jsonify(util2.classify_image(image_data))
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response

if __name__ == "__main__":
    print("starting Python Flask Server For Sports Celebrity Image Classification...")
    util2.load_saved_artifacts()  # Load the model and artifacts before starting the server
    app.run(port=5000)