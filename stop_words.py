stop_words= {'the', 'and', 'is', 'in', 'on', 'at', 'a'}
most={}
def read():
    with open('large_text.txt','r')as file:
        reader=file.read()
        reader=reader.split()

    for word in reader:
        if word not in stop_words:
                if word not in most:
                    most[word]=1
                elif word in most:
                    most[word]+=1
    sorted_most=sorted(most.items(),key=lambda x:x[1],reverse=True)
    for i,v in sorted_most[:10]:
         print(f'{i}:{v}')
read()



