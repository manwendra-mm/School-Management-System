# Authentication plugin ‘caching_sha2_password’ is not supported

# the above error occurs if auth_plugin='mysql_native_pass...' attribute is not used

# Find it's solution from: https://www.askpython.com/python/examples/fix-caching_sha2_password-is-not-supported 


#SOURCE CODE FOR SCHOOL MANGEMENT SYSTEM
print('*******School Management******') 

#creating database 
import mysql.connector 


mydb=mysql.connector.connect(host='localhost',user='root', passwd='1234', auth_plugin='mysql_native_password') 
mycursor=mydb.cursor() 
mycursor.execute('create database if not exists pyschool') 
mycursor.execute('use pyschool') 

#creating required tables 
mycursor.execute('create table if not exists pystudents(name varchar(50) not null,clas varchar(25) not null,roll_no varchar(25),gender char(1))') 
mycursor.execute('create table if not exists pystaff(name varchar(50) not null,gender char(1),subject varchar(25) not null,Salary varchar(25))') 
mydb.commit() 
while True: 
    print('\n\n1.Enter Data for new student') 
    print('2.Enter Data for new Staff Data') 
    print('3.Search Student Data') 
    print('4.Search Staff Data') 
    print('5.Remove Student Record') 
    print('6.Remove Staff Record') 
    print('7.Exit') 
    ch=int(input('Enter Your Choice:'))

    #Checking for valid choice... Testcase for abnormal value
    if ch>=8 or ch<1: 
        print("Wrong choice")

    #PROCEDURE For Entering New Student Record 
    elif ch==1: 
        print('All information prompted are mandatory to be field') 
        n=input('Enter name:') 
        name=n.title() 
        classs=int(input('Enter Class:')) 
        if classs>12: 
            print("Invalid input") 
            continue 
        else: 
            classs=str(classs) 
        roll_no=input('Enter Roll Number:') 
        g=input('Enter Gender(M/F):') 
        gender=g.title() 
        if gender=="M" or gender=="F": 
            mycursor.execute("insert into pystudents values('"+name+"','"+classs+"','"+roll_no+"','"+gender+"')") 
            mydb.commit() 
            print('Student record has been saved successfully!!') 
        else: 
            print("Invalid input") 

    #PROCEDURE For Entering A New Staff Record 
    elif ch==2: 
        s=input('Enter Staff Member Name:') 
        sname=s.title() 
        d=input('Enter Department Or Subject:') 
        dep=d.title() 
        sal=int(input('Enter Salary:')) 
        g=input('Enter Gender(M/F):') 
        gender=g.title() 
        if gender=="M" or gender=="F":     
            
            mycursor.execute("insert into pystaff values('"+sname+"','"+gender+"','"+dep+"','"+str(sal)+"')") 
            mydb.commit() 
            print('Staff record has been saved sucessfully!!') 
        else: 
            print("The Gender is Invalid ") 
            
    #PROCEDURE For Displaying Student Record 
    elif ch==3: 
        roll_no=input('Enter Student Roll No.') 
        mycursor.execute("select*from pystudents where roll_no='"+roll_no+"'") 
        for i in mycursor: 
            name,clas,roll_no,gender=i 
            print() 
            print(f"Name:-{name}") 
            print(f"Class:-{clas}") 
            print(f"Roll Number:-{roll_no}") 
            print(f"Gender:-{gender}") 
            break 
        else: 
            print("Roll no.",roll_no,"doesn't exists") 

    #PROCEDURE For Displaying Staff Record 
    elif ch==4: 
        n=input('Enter Name:') 
        name=n.title() 
        mycursor.execute("select*from pystaff where name='"+name+"'") 
        for i in mycursor: 
            name,gender,dep,sal=i 
            print() 
            print(f"Name:-{name}") 
            print(f"Gender:-{gender}") 
            print(f"Department:-{dep}") 
            print(f"Salary:-{sal}") 
            break 
        else: 
            print("Name:",name,"doesn't exists") 
    #PROCEDURE For Deleting Student Record 
    elif ch==5: 
        r_no=input('Enter Roll No.') 
        mycursor.execute("select*from pystudents where roll_no='"+r_no+"'") 
        for i in mycursor: 
            mycursor.execute("delete from pystudents where roll_no='"+r_no+"'") 
            mydb.commit() 
            print('Student Record is sucessfully deleted') 
            break 
        else: 
            print("Roll no:",r_no,"doesn't exists") 
    #PROCEDURE For Deleting Staff Record 
    elif ch==6: 
        n=input('Enter Name:') 
        name=n.title() 
        mycursor.execute("select*from pystaff where name='"+name+"'") 
        for i in mycursor: 
            mycursor.execute("delete from pystaff where name='"+name+"'") 
            mydb.commit() 
            print('Staff Record is sucessfully deleted') 
            break 
        else: 
            print("Name:",name,"doesnot exists") 
    elif ch==7: 
        print("Thank You For Visiting Us.") 
        break 
    







    
