#Variables And Data Types

x=5
name="nayana"
y=2.7
true = True

#print(type(x))
#print(type(name))
#print(type(y))
#print(type(true))




#Arthmetic operators

a=27
b=15
#print(a+b)


#Type conversion

a= 15 
#print(float(a))

s=78
#print(int(s))

age=56
#age_data=print(float(age))

g=34
age=43
#print(int(g)+age)


#assinging values to multiple variables

x,y,z=4,5,6
#print(x,y,z)

a,b,c=1,2,3
#print(a,b,c)

#assigning same value to multiple variables

x=y=z=10 
#print(x,y,z)

a=b=c=2
#print(a,b,c)

#variable reassignment

x=45
#print(x)

X=56
#print(X)




#  Output and input 

boy_name=input("boy_name:")
girl_name=input("girl_name :")

print(boy_name,"loves" ,girl_name)

boy_name=(input("boy_name:"))
boy_age=int(input("boy_age:"))
girl_name=(input("girl_name:"))
girl_age=int(input("girl_age:"))

age_diff = abs(girl_age - boy_age)

print(f"{boy_name} loves {girl_name}.age_difference_is {age_diff}")





#marks  caluculations



accountancy_marks=int(input("accountancy_marks:"))
economics_marks=int(input("economics_marks:"))

total_marks=(accountancy_marks+economics_marks)

#print(f"{accountancy_marks}+{economics_marks}={total_marks}")
#print(f"total_marks:{total_marks}")



# money tracker

total_money=int(input("total_money: "))
money_spent=int(input("money_spent: "))
left_over_money=(total_money-money_spent)

#print(f"left_over_money : {left_over_money}")



#age caluculations

birth_year=int(input("birth_year"))
present_year=int(input("present_year"))

present_age= abs(birth_year - present_year)

print(f"present_age : {present_age}")




#item price and quantity calculations

item_price=int(input("item_price"))
item_quantity=int(input("item_quantity"))

total_item=(item_price*item_quantity)

print(f"total_item : {total_item}")





# subject percentage caluculators


marks_obtained=int(input("marks_obtained: "))
max_marks=int(input("max_marks: "))

marks_awarded=(marks_obtained / max_marks *100)

print(f"marks_awarded = {marks_awarded}")


#string manipulation


first_name = "mary"
last_name = "joseph" 
full_name = first_name + " " + last_name

print(full_name)


# repetation

greeting = "hello" *6
print(greeting)


# upper case , lower case , strip , replace


message= "warning ! "

print(message.upper())
print(message.lower())
print(message.strip()*3)
print(message.replace('warning' ,'alert'))



# qoutes


name= '''she said "hello"'
     he said "hi" '''

print(name)





# assesing string character

name="nayana"
print(name[3])


# string slicing


name="nayana"
print(name[3:5])

print(name[0:5]) #output:python (extracts from index 0 to 4)
print(name[:5]) # output : python same as above
print(name[5:]) # programming (from index 5 to end)

#start : end +1 : step  
#backward indexing

print(name[-4])


# escape strings 
#\n
#\t








