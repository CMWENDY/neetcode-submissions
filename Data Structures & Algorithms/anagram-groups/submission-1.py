class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        map = defaultdict(list)

        for str in strs:
            count_arr = [0] * 26 # creating a character frequency array 
            for char in str:
                # ord() provides the ASCII value of a character
                j = ord(char) - ord('a') # correctly provides the index to inc
                count_arr[j] += 1
            # converting arr into tup to have as key for grouping of strings
            key = tuple(count_arr) 
            map[key].append(str)
        
        i = 0
        for key in map:
            ans.append(map[key])
            i += 1
        
        return ans
            

            
                
            

        
                

                



        