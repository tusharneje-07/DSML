import pandas as pd
from sklearn.tree import DecisionTreeClassifier

data = [
    {'Age':'Young',  'Gender':'Female', 'Income':'High',   'PrevBuyer':'No',  'Buys':'No'},
    {'Age':'Young',  'Gender':'Female', 'Income':'High',   'PrevBuyer':'Yes', 'Buys':'Yes'},
    {'Age':'Middle', 'Gender':'Female', 'Income':'High',   'PrevBuyer':'No',  'Buys':'Yes'},
    {'Age':'Senior', 'Gender':'Female', 'Income':'Medium', 'PrevBuyer':'No',  'Buys':'Yes'},
    {'Age':'Senior', 'Gender':'Male',   'Income':'Low',    'PrevBuyer':'No',  'Buys':'No'},
    {'Age':'Senior', 'Gender':'Male',   'Income':'Low',    'PrevBuyer':'Yes', 'Buys':'Yes'},
    {'Age':'Middle', 'Gender':'Male',   'Income':'Low',    'PrevBuyer':'Yes', 'Buys':'Yes'},
    {'Age':'Young',  'Gender':'Female', 'Income':'Medium', 'PrevBuyer':'No',  'Buys':'No'},
    {'Age':'Young',  'Gender':'Male',   'Income':'Low',    'PrevBuyer':'Yes', 'Buys':'Yes'},
    {'Age':'Senior', 'Gender':'Female', 'Income':'Medium', 'PrevBuyer':'Yes', 'Buys':'Yes'},
    {'Age':'Young',  'Gender':'Male',   'Income':'Medium', 'PrevBuyer':'Yes', 'Buys':'Yes'},
    {'Age':'Middle', 'Gender':'Male',   'Income':'Medium', 'PrevBuyer':'No',  'Buys':'Yes'},
    {'Age':'Middle', 'Gender':'Female', 'Income':'High',   'PrevBuyer':'Yes', 'Buys':'Yes'},
    {'Age':'Senior', 'Gender':'Male',   'Income':'Medium', 'PrevBuyer':'No',  'Buys':'No'},
]

data = pd.DataFrame(data)

for column in data:
    data[column] = data[column].astype('category').cat.codes


X = data.drop('Buys', axis=1)
y = data['Buys']

clf = DecisionTreeClassifier()
clf = clf.fit(X, y)

test = pd.DataFrame([{
    'Age':'Senior',
    'Gender':'Male',
    'Income':'High',
    'PrevBuyer':'No'
}])

for column in test:
    test[column] = test[column].astype('category').cat.codes
    
prediction = clf.predict(test)
print("Prediction for test data:", "Yes" if prediction[0] == 1 else "No", prediction)