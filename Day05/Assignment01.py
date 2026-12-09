num_square=lambda num : num * num
print("Square of 5 is",num_square(5))

gst_cal=lambda amt :  amt + (amt * 18/100)
print("18% GST on amount is",gst_cal(1500))

tran_check=lambda amt : True if amt > 50000 else False
print("Is transaction amount greater than 50,000?",tran_check(60000)) 
print("Is transaction amount greater than 50,000?",tran_check(50000)) 