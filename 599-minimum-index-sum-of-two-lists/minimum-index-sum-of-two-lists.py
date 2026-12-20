class Solution(object):
    def findRestaurant(self, list1, list2):
        index_map = {word: i for i, word in enumerate(list1)}
        sum_groups = {}
        
        for j, word in enumerate(list2):
            if word in index_map:
                s = j + index_map[word]
                if s not in sum_groups:
                    sum_groups[s] = []
                sum_groups[s].append(word)
                
        return sum_groups[min(sum_groups.keys())]