from flask import Flask, request, jsonify, render_template
import tensorflow as tf
import numpy as np
from PIL import Image

app = Flask(__name__, template_folder="frontend", static_folder="frontend", static_url_path="/frontend")

app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024



model= tf.keras.models.load_model("model/cat_dog_model.keras")

@app.route('/')
def home():
    return render_template('basic.html')


@ app.route('/predict', methods =['POST'])
def predict():
    try:
        if 'image' not in request.files:
            return jsonify({"error": "No image uploaded"}), 400

        file = request.files['image']

        if file.filename == '':
            return jsonify({"error": "No file selected"}), 400

        
        image = Image.open(file).convert('RGB')
        image = image.resize((256,256))
        image = np.array(image) / 255.0
        image = np.expand_dims(image, axis=0)
        prediction = model.predict(image)[0][0]
        result = "Dog" if prediction >= 0.5 else "Cat"
        return jsonify({"prediction": result})
    except Exception:
         return jsonify({"error": "Not a valid image"}), 400

if __name__=="__main__":
    app.run(debug= True)






        
