from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load the trained Random Forest model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction_text = None
    alert_class = ""
    
    if request.method == "POST":
        try:
            
            features = [                            
                int(request.form["age"]),          
                int(request.form["gender"]),        
                int(request.form["height"]),       
                float(request.form["weight"]),     
                int(request.form["ap_hi"]),        
                int(request.form["ap_lo"]),         
                int(request.form["cholesterol"]),   
                int(request.form["gluc"]),          
                int(request.form["smoke"]),         
                int(request.form["alco"]),          
                int(request.form["active"])         
            ]
        
            final_features = [np.array(features)]
            prediction = model.predict(final_features)
            
            if prediction[0] == 1:
                prediction_text = "High Risk: The model indicates a presence of cardiovascular disease."
                alert_class = "danger"
            else:
                prediction_text = "Low Risk: The model indicates no current sign of cardiovascular disease."
                alert_class = "success"
                
        except Exception as e:
            prediction_text = f"An error occurred: {str(e)}"
            alert_class = "error"

    return render_template("index.html", prediction_text=prediction_text, alert_class=alert_class)

if __name__ == "__main__":
    app.run(debug=True)