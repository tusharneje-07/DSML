from math import sqrt, pow

data = {
"P1":[0.1,0.6],
"P2":[0.15,0.71],
"P3":[0.08,0.9],
"P4":[0.16, 0.85],
"P5":[0.2,0.3],
"P6":[0.25,0.5],
"P7":[0.24,0.1],
"P8":[0.3,0.2]
}

k = 2

m1 = data["P1"]
m2 = data["P8"]
means = [m1,m2]


def calc_distance(p1, p2):
    return sqrt(pow((p1[0]-p2[0]),2) + pow((p1[1]-p2[1]),2))

def calculate_k_means(data,k,means):
    clusters = {}
    for mean in means:
        clusters[means.index(mean)] = []
    
    for key in data:
        distances = []
        for mean in means:
            distance = calc_distance(data[key], mean)
            distances.append((key, distance, means.index(mean)))
        
        clusters[min(distances)[2]].append(key)

    new_means = []
    for m in clusters:
        sum_x = 0
        sum_y = 0
        for point in clusters[m]:
            sum_x += data[point][0]
            sum_y += data[point][1]
        
        new_mean = [sum_x/len(clusters[m]), sum_y/len(clusters[m])]
        new_means.append(new_mean)
        
    return new_means,clusters
            
            
for i in range(10):    
    print("Iteration", i+1)
    print("Means", means)
    means, clusters = calculate_k_means(data, k, means)
    for m in clusters:
        print("Cluster", m+1, ":", clusters[m])
    print("Updated Means:", means)
    print()