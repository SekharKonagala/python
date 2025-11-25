import mysql.connector as db
import matplotlib.pyplot as p
con=db.connect(user="root",password="chanti123",host="localhost",database="vcube")
cur=con.cursor()
cur.execute("""with xyz as(
select *,lag(hiredate)over(order by hiredate asc)as 'prev_doj'
from employee)
select ename,datediff(hiredate,prev_doj)as 'diff' from xyz""")
y_data=[0 if t[1] is None else t[1] for t in cur.fetchall()]
x_data=[i for i in range(1,11)]
p.plot(x_data,y_data)
p.show()
cur.close()
con.close()
