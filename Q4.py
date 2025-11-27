from math import log2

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

def entropy_target(attribute, positive_value):
    count_yes = 0
    count_no = 0
    for i in data:
        if i.get(attribute) == positive_value:
            count_yes += 1
        else:
            count_no += 1
    
    total = count_yes + count_no
    if count_no == 0 or count_yes == 0:
        return 0
    else:
        return -1 * ((count_yes / total) * log2((count_yes / total)) +
                      (count_no / total) * log2((count_no / total)))

def calculate_entropy(data,attribute, target, positive_value, entropy_target):
    unique = set()
    for i in data:
        unique.add(i.get(attribute))

    entropy = []
    pack = {}
    for u in unique:
        total_count = 0
        positive_count = 0
        negetive_count = 0
        for i in data:
            if i.get(attribute) == u:
                total_count += 1
                if i.get(target) == positive_value:
                    positive_count += 1
                else:
                    negetive_count += 1
                    
        if negetive_count == 0 or positive_count == 0:
            calc_entropy = 0
        else:
            calc_entropy = -1 * ((positive_count / total_count) * log2((positive_count / total_count)) +
                (negetive_count / total_count) * log2((negetive_count / total_count)))
        
        pack[u] = (total_count, calc_entropy)
    
    sum = 0
    for k, v in pack.items():
        sum = sum + ((v[0] / len(data)) * v[1])
    
    gain = target_entropy - sum
    return gain

target_attribute = 'Buys'
positive_value = 'Yes'
target_entropy = entropy_target(target_attribute, positive_value)    

overall_entropy = []
for line in data[0].keys():
    if line != target_attribute:
        overall_entropy.append([line, calculate_entropy(data, line, target_attribute, positive_value, target_entropy)])
    
    
print(max(overall_entropy))