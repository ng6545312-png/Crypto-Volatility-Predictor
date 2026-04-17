from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load the saved model
model = pickle.load(open('model.pkl','rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Get values from the HTML form
    # Features: [close, volume, marketCap, vol_lag_1]
    input_features = [float(x) for x in request.form.values()]
    final_features = [np.array(input_features)]
    
    # Make prediction
    prediction = model.predict(final_features)
    output = round(prediction[0], 4)

    return render_template('index.html', prediction_text=f'Predicted Volatility: {output}')

if __name__ == "__main__":
    app.run(debug=True)