def func_without_exception():
    print ('Enter the net sales for :')
    previous =  float (input('Prior period: ')) 
    current = float ( input ('Current period: '))
    change = (current -previous ) * 100 / previous

    if change > 0 : 
        result = f"Sales increase {abs (change)} %"
    else :
        result = f"Sales increase {abs (change)} %"
    print(result)

# func_without_exception()
# if you give for previous 0 , then an expetion wiill occur 
# see this 
# (.venv) ➜  python /Users/omar/Desktop/programming/python/.venv/bin/python /Users/omar/Desktop/programming/python/exce
# ptions.py
# Enter the net sales for :
# Prior period: 100
# Current period: 120
# Sales increase 20.0 %
# (.venv) ➜  python 


# same function but with exception handling 
def func_with_exception ():
    try:
        print ('Enter the net sales for :')
        previous =  float (input('Prior period: ')) 
        current = float ( input ('Current period: '))
        change = (current - previous ) * 100 / previous
        if change > 0 : 
                result = f"Sales increase {abs (change)} %"
        else :
                result = f"Sales increase {abs (change)} %"
        print(result) 

    except Exception as error:
         print(error)

# func_with_exception()  




def func_div_zero (x,y): 
     try:
          print (x/y)
     except ZeroDivisionError as zd:
        print (zd)

     except Exception as error:
          print(error)


func_div_zero(10,2)
func_div_zero(10,0)


