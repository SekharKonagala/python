veg=['tomoto','potato','carrot','brinjal','onion']
quantity=[20,15,13,16,25]
s_price=[22,33,30,35,25]
c_price=[20,30,28,33,23]
while True:
    print('1.owner selection:')
    print('2.user selection:')
    ch=int(input('choose one option:'))
    if ch==1:
           print('1.Add items to inventory')
           print('2.remove item')
           print('3.update item')
           print('4.view inventory')
           print('5.view user details')
           print('6.view report')
           print('7.total revenue ')
           print('8.itemized profit')
           print('9.exit')
           h=int(input('choose one option:'))
           if h==1:
               print('*'*10,'ADD ITEMS','*'*10)
               t_veg=input('enter the vegitable adding to the Inventory:')
               t_quantity=int(input('enter the quantitity of adding the vegitable:'))
               t_price=int(input('enter the selling price of adding vegitable:'))
               t_cprice=int(input('enter the cost price of the  adding vegitable:')) 
               veg.append(t_veg)
               quantity.append(t_quantity)
               sel_price.append(t_price)
               c_price.append(t_cprice)                     
               print('successfully adding the vegitables to inventry')
            elif h==2:
                 print('*'*10,'REMOVE ITEM','*'*10)
                 item=input('which vegitable do you want to remove:')
                 if item in veg:
                    id1=veg.index(item)
                    veg.pop(id1)
                    quantity.pop(id1)
                    sel_price.pop(id1)
                    c_price.pop(id1)
                    print('successfully removing the iems in  inventry')
             elif h==3:
                  print('*'*10,'UPDATE ITEMS','*'*10)
                  item12=input('which vegitable prices do you want to modify:')
                  if item12 in veg:
                     id2=veg.index(item12)
                     r_quan=int(input('enter the modified quantity of vegitables :'))
                     r_selprice=int(input('enter the modified selling price  of vegitables :'))
                     r_cprice=int(input('enter the modified cost price of vegitables :'))
                     quantity[id2]=r_quan
                     sel_price[id2]=r_selprice
                     c_price[id2]=r_cprice
                     print('successfully Updating the iems in inventry')  
            elif h==4:
                  print('*'*10,'View Inventry','*'*10)
                  print('vegitables'+' '+'quantity')
                  for i in zip(veg,quantity):
                        print(i)
            elif h==5:
                  print('*'*13,'View User Details','*'*12)
                  li=len(h)
                  for i in range(li):
                     print('username'+'    '+'phno')
                     print(str(h[i])+' :   '+str(e[i]))
            elif h==6:
                  print('*'*10,'report','*'*10)
                  for i in zip(veg,quantity):
                     print(i)
            elif h==7:
                  print('*'*10,'total revenue','*'*10)
                  print('total revenue of the vegitables',s,'/-')
                  print('*'*10,'Total profit','*'*10)
                  m=kg*sel_price[idx]
                  k+=[m]
                  s=sum(k)
                  totalprofit=s-s3                          
                  print('selling price',s,'-','cost price',s3,'=',totalprofit)                           
                  print('The total profit of whole day :',totalprofit,'/-')                         
            elif h==8:
                  print('*'*13,'Itemized profit','*'*13)
                  profits = [sel_price - c_price for sel_price, c_price in zip(sel_price,c_price)]  
                  total_profit = sum(profits)
                  for veg,profits in zip(veg,profits):
                      print(f"{veg}:{profits}")
                  print("Total Profit:", total_profit)    
            elif h==9:
                break
         elif ch==2:
         print('1.Add cart')
         print('2.remove cart')
         print('3.modify cart')
         print('4.view cart')
         print('5.billing')
         print('6.exit')
         n=int(input('choose one option:'))
         if n==1:
             while True:
                 item=input('what do you want:')
                 if item in veg:
                    qty=float(input('how many kgs you want:'))
                    idx=veg.index(item)
                    if qty<=quantity[idx]:
                        amt=price[idx]*qty
                        print('please pay',amt)
                        quantity[idx]=quantity[idx]-qty
                    else:
                        print('out of stock')
                  else:
                       print('item should be added to cart')
         elif n==2:
             print('vegutables:',cart)
             print('quantity:',u_qua)
             item1=input('enter a vegitable you should want to remove :')
             if item1 in cart:
                 idx=cart.index(item1)
                 cart.pop(idx)
                 u_qua.pop(idx)
             else:
                    print('item is not in cart')
                    print('item should be removed from cart')
                    print('vegutables:',cart)
                    print('quantity:',u_qua)
         elif n==3:
              print('vegutables:',cart)
              print('quantity:',u_qua)
              mod=input('enter the modified item/quantity:')
              if mod in cart:
                  idx1=cart.index(mod)
                  user=int(input('enter the quantity you should modify:'))
                  u_qua[idx1]=user
                else:
                    print('enter item not in your card')
                    print('items should be modified of your card')
                    print('vegitables:',cart)
                    print('quantity:',u_qua)
         elif n==4:
              print('*'*15,'view cart','*'*15) 
                for i in range(le):
                    total=y[i]*t[i]
                    print(j[i]+' '+str(y[i])+'*'+str(t[i])+' '+':'+str(total))                          
         elif n==5:
              print('*'*20,'billing','*'*20)
              username=input('enter your good name plase sir/madam:')
              phno=int(input('enter your phone number :'))
              h+=[username]
              e+=[phno]
              for i in range(le):
                  total=y[i]*t[i]
                  print(j[i]+'  '+str(y[i])+'*'+str(t[i])+'  '+':'+str(total))                           
               print('total ammount:',s,'/-')
                
               print('Thank you sir visit again')
         elif n==6:
             break
    else:
        print('once the option you entered')


    
