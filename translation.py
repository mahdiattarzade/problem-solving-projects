numb = int(input('the number: '))
full_dic = dict()
for u in range(0,numb):
    translations = str(input())
    trans_list = translations.split('.')
    for j in range(1,3):
        full_dic[trans_list[j]]= trans_list[0]

sentense=str(input('sentence: '))
divide_s=sentense.split()
lis=[]
for k in range(0,len(divide_s)):
    tempt=divide_s[k]
    if tempt in full_dic:
       tempt=full_dic[tempt]
       lis.append(tempt)
    else:
        lis.append(tempt)
print(' '.join(lis))