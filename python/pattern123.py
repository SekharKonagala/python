#enter a number:5
'''
*****
*   *
*   *
*   *
*****

n=int(input('enter a number:'))
i=1
star='*'
space=' '
while i<=n:
    if i==1 or i==n:
        print(star *n)
    
    else:
        print(star,space*(n-2),star,sep='')
        
    i=i+1'''


# Calculate Discount
'''amount=7000
if amount>10000:
    discount=amount*0.3
elif amount>5000:
    discount=amount*0.2
elif amount>1000:
    discount=amount*0.1
else:
    discount=0
final_price=amount-discount
print(f"amount={amount:.2f}")
print(f"discount={discount:.2f}")
print(f"final_price={final_price:.2f}")'''


