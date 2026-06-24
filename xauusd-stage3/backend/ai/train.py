
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Replace with historical XAUUSD data
sample={
'RSI':[30,70,35,65],
'MACD':[1,-1,0.7,-0.8],
'EMA_DIFF':[2,-2,1,-1],
'TARGET':[1,0,1,0]
}

df=pd.DataFrame(sample)
X=df[['RSI','MACD','EMA_DIFF']]
y=df['TARGET']
model=RandomForestClassifier()
model.fit(X,y)
joblib.dump(model,'xau_model.pkl')
print('Model saved')
