import pickle

# load model once
with open("ml/rice_model_1.pkl", "rb") as f:
    May = pickle.load(f)
    
with open("ml/rice_model_2.pkl", "rb") as f:
    June = pickle.load(f)
    
with open("ml/rice_model_3.pkl", "rb") as f:
    July = pickle.load(f)
    
with open("ml/rice_model_4.pkl", "rb") as f:
    August = pickle.load(f)
    
with open("ml/rice_model_5.pkl", "rb") as f:
    September = pickle.load(f)
    
with open("ml/rice_model_6.pkl", "rb") as f:
    October = pickle.load(f)
    
with open("ml/rice_model_7.pkl", "rb") as f:
    November = pickle.load(f)   
