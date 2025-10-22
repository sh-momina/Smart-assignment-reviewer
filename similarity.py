from sklearn.metrics.pairwise import cosine_similarity
import distance

def check_similarity(data1, data2):
    
    return cosine_similarity(data1, data2)
    # return distance.levenshtein(data1, data2)