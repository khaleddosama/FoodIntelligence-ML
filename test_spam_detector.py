from pathlib import Path
import sys
import csv
import joblib
import pandas as pd
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

root = Path(__file__).resolve().parent
spam = root / 'SpamDetector'
sys.path.insert(0, str(spam))
from predict import predict_spam, model, vectorizer, preprocess_text

data = joblib.load(spam / 'data' / 'test_data.pkl')
y = data['y_test']
frame = pd.read_csv(spam / 'data' / 'processed_spam.csv', keep_default_na=False)
rows = frame.loc[y.index]
if not np.array_equal(rows['encoded_label'].to_numpy(), y.to_numpy()):
    raise ValueError('Test labels do not match CSV rows; stopping.')
features = vectorizer.transform(rows['message'].map(preprocess_text))
print('Feature rows matching saved test features:', np.sum(np.asarray((features != data['X_test']).getnnz(axis=1)) == 0), '/', len(y))
actual = y.map({0:'Ham', 1:'Spam'}).tolist()
baseline = [ {0:'Ham',1:'Spam'}[x] for x in model.predict(data['X_test']) ]
predicted = [predict_spam(str(message).strip()) for message in rows['message']]
print('Test messages:', len(actual))
print('Saved-feature baseline accuracy: {:.2%}'.format(accuracy_score(actual, baseline)))
print('GUI prediction accuracy: {:.2%}'.format(accuracy_score(actual, predicted)))
print('Prediction agreement with baseline: {:.2%}'.format(accuracy_score(baseline, predicted)))
print(classification_report(actual, predicted, labels=['Ham','Spam'], digits=4, zero_division=0))
print('Confusion matrix (rows actual, columns predicted: Ham, Spam):')
print(confusion_matrix(actual, predicted, labels=['Ham','Spam']))
out = root / 'spam_test_results.csv'
with out.open('w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerow(['row_index','message','actual','predicted','correct'])
    for i, msg, a, p in zip(rows.index, rows['message'], actual, predicted):
        writer.writerow([i,msg,a,p,a==p])
print('Full results:', out)
