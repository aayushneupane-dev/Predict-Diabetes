import numbers as np 

import joblib 
model = joblib.load ('saved/DTree_model.pkl')

def predict_diabetes(Input):
  result = model.predict(Input)
  
  return result 
