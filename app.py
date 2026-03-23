from flask import Flask,request,jsonify# jsonify for output,request for input,flask for api
import pickle
app=Flask(__name__)

model=pickle.load(open('model.pkl','rb'))
@app.route('/')
def home():
    return "API running!"

#prediction route(main function)
@app.route('/predict',methods=['POST'])
def predict():
    
    data=request.json
    
    exp=data["Experience"]
    result=model.predict([[exp]])
    
    return jsonify({
        "Salary":int(result[0])
    })
    
if __name__=='__main__':
    app.run(debug=True)
    