class Solution:
    def sortSentence(self, s: str) -> str:
        words = s.split()           
        total_words = len(words)    
        result = []
        for i in range(1, total_words + 1):
            target = str(i) 
            
            for i in words:
                if i[-1] == target:
                    cw = i[:-1]   
                    result.append(cw) 
                    break                     

        return " ".join(result)