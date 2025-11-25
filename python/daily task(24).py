# Connect to database
'''import mysql.connector as db
con=db.connect(user='root',password='chanti123',host='localhost',database='college')
cur=con.cursor()
cur.execute('select * from student')
cur.close()
con.close()'''

# update table
'''import mysql.connector as db
con=db.connect(user='root',password='chanti123',host='localhost',database='college')
cur=con.cursor()
id=int(input("Enter id number:"))
new_marks=int(input("Enter a new marks:"))
cur.execute('update student set marks=%s where id=%s',(new_marks,id))
con.commit()
cur.close()
con.close()
'''

# Insert data
'''
import mysql.connector as db
con=db.connect(user='root',password='chanti123',host='localhost',database='college')
cur=con.cursor()
cur.executemany('''insert into student(id,name,marks)values(%s,%s,%s)''',[(4,'raju',67),(5,'gopi',76),(6,'sai',45)])
con.commit()
cur.close()
con.close()'''



