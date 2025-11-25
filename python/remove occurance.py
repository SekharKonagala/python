s='we are learning python are are'
what=input('what do you replace:')
whom=input('with whom:')
occurance=int(input('which occurance:'))
if what in s and occurance<=s.count(what):
    cnt=0
    for i in range(0,len(s)):
        if what==s[i:i+len(what)]:
           cnt=cnt+1
           if cnt==occurance:
              output=s[:i]+whom+s[i+len(what):]
    print(output)
else:
    print('replace is not possible')
        
    
    
