print('Welcome to the pattern generator and number analyzer !')
print('---select option---')
print('1.generate a pattern')
print('2.analyze a range of number')
print('3.exit')

choice=int(input('Enter your choice:-'))

if choice==1:
    rows=int(input('enter your choice:'))

    for i in range(1,rows+1):
      for j in range(i,i+1):
        print('*',end='')
    print()

elif choice==2:
    a=(int(input('Enter the start of the range:')))
    b=(int(input('Enter the end of the range:')))

    for i in range(a,b+1):
       if i%2==0:
            print('number',i,'is even')
    else:
        print('number',i,'is odd')

    sum=a+b
    print('sum of all number:',sum)

elif choice==3:
    print(print('Exiting the program.goodbye!'))
else:
    print('invalid sorry')          


