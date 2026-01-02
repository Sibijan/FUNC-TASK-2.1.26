
def lastsecremov(**re):
    if re:
        lst=list(re.keys())[-1]
        re.pop(lst)
        return re
print(lastsecremov(a=2,b=4,c=6))  
