# import re
# from collections import defaultdict

class WordAnalyzer:
    def __init__(self,text:str):
        self.text=text
        self._dict:dict[int]= defaultdict(int)

    def extract_text(self):
        words=re.findall(r'\b\w+\b',self.text)
        for word in words:
            self._dict[word]+=1

    def most_common(self)-> list[tuple[str,int]]:

        return sorted(self._dict.items(),key=lambda word:- word[1])[:3]
    

    def specific_words(self,pattern:str):

        regex=re.compile(pattern)
   
        return [word for word in self._dict if regex.fullmatch(word) ]
        #  return list(filter(lambda w:len(w)== 5,self._dict ))
    @staticmethod
    def clean_text(text:str):

        return re.sub(r',[^\w\s]','',text).rstrip()
    
    def __repr__(self):
        return f'word was analyzed {len(self._dict)} '

        

    
    

text = """
Python is powerful... and fast;
plays well with others;
runs everywhere;
is friendly & easy to learn;
is Open.
"""

words=WordAnalyzer(text)
#print(words)
#print(words.extract_text())
#print(words.most_common())
#print(words.specific_words(r'[a-z]{5}'))
#print(WordAnalyzer.clean_text(text))
#print(words)

p=range(1,100)[1:90]
print(p)