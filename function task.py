#task 1:(one model)
def find_key(key,**s):
    if key in s:
        return f"key({key}) found with value:{s[key]}"
    else:
        return f"key({key}) not found"

print(find_key("age",name="sibijan",age=23))
print(find_key("age",name="sibijan",city="kanniyakumari"))

#task 1:(another model) to print all keys
def fn_key(**g):
    for i in g.keys():
        print(i)
fn_key(age=23,name="sibijan")

#task 2: to print all values
def fn_key(**g):
    for i in g.values():
        print(i)
fn_key(age=23,name="sibijan")

#task 3: to sum all values
def summm(**ss):
    return sum(ss.values())
print(summm(a=1,b=3,c=5,d=6))

#task 4: to find even numbers
def to_find_even(**f):
    for k in f.values():
        if k%2==0:
            print("EVEN NUMS ARE:",k)
to_find_even(a=1,b=3,c=4,d=6)

#task 6: to find perfect numbers
def is_perfect(*args):
    for n in args:
        if n <= 0:
            print(f"{n} is not a Perfect Number")
        else:
            total = 0
            for i in range(1, n):
               if n % i == 0:
                  total += i
        
        if total == n:
            print(f"{n} is a Perfect Number")
        else:
            print(f"{n} is not a Perfect Number")

is_perfect(6, 28, 10)

#task7:
def remove_lastkey(**g):
    if g:
        lst_key=list(g.keys())[-1] #this make it to list then take last key[-1]
        g.pop(lst_key) #here i call g then pop(lst_key) it removes last key in the list
        return g #here it returns after removing last value in the list and store it in the function

print(remove_lastkey(a=10,b=20,c=29))
    
#task 8:
class calculator:
    def __init__(self,a,b):
        self.y=a
        self.x=b
    
    def add(self):
        print("addition of a and b are:",self.y + self.x)
    def sub(self):
        print("substraction of a na b are:",self.y - self.x)
    def mul(self):
        print("multiplication of a and b are:",self.y * self.x)
    def div(self):
        print("division of a and b are:",self.y / self.x)    
        
a=calculator(1,2)
a.add()
a.sub()
a.mul()
a.div()


#task 9:
def pali(stri):
    if stri==stri[::-1]:
        print(stri,"is an palindrome")
    else:
        print(stri,"is not an paindrome")

pali("sis")

#task 10:
def pali(stri):
    vowels="AEIOUaeiou"
    ct=0
    for ch in stri:
        if ch in vowels:
             ct+=1
    if ct!=0:
        print("it is an vowel")
    else:
        print("it is not an vowel")
  

pali("si")




    


    
    

