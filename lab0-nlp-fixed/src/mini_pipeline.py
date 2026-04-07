import random, json, os
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score

os.makedirs("results", exist_ok=True)

def set_seed(seed):
    random.seed(seed)
    np.random.seed(seed)

def load_data():
    texts=["toi yeu AI","AI rat hay","toi ghet bug","bug rat kho chiu","code rat vui","toi thich code","AI thong minh","toi ghet loi","hoc AI vui","debug rat met"]
    labels=[1,1,0,0,1,1,1,0,1,0]
    return texts,labels

def preprocess(texts):
    return [t.lower().strip() for t in texts]

def run_pipeline(seed=42):
    set_seed(seed)
    texts,labels=load_data()
    texts=preprocess(texts)

    X_train,X_test,y_train,y_test=train_test_split(texts,labels,test_size=0.3,random_state=seed)

    vectorizer=TfidfVectorizer()
    X_train_vec=vectorizer.fit_transform(X_train)
    X_test_vec=vectorizer.transform(X_test)

    model=LogisticRegression(random_state=seed)
    model.fit(X_train_vec,y_train)

    preds=model.predict(X_test_vec)

    acc=accuracy_score(y_test,preds)
    f1=f1_score(y_test,preds,average="macro")

    result={"accuracy":acc,"macro_f1":f1,"seed":seed,"n_train":len(X_train),"n_test":len(X_test)}

    with open("results/lab0_metrics.json","w") as f:
        json.dump(result,f,indent=2)

    return result,vectorizer

if __name__=="__main__":
    run_pipeline()
