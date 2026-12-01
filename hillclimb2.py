def hill_climbing(func,start,max_iter=1000,step=0.01):
	x=start
	for _ in range(max_iter):
		fx = func(x)
		fxp = func(x+step)
		fxn = func(x-step)

		if (fxp>fx and fxp>=fxn):
			x+=step
		elif (fxn>fx and fxn>fxp):
			x-=step
		else:
			break
	return x,func(x)


if (__name__=='__main__'):
	while True:
		try: 
			func_str = input("Enter the function in string format")
			func = eval(f"lambda x:{func_str}")
			func(0)
			break

		except Exception as e:
			print(f"Invalid function, Please try again, error {e}")

	while True:
		try:
			start = float(input("Enter the starting value"))
			break
		except ValueError:
			print("Invalid Input. Please enter a valid number")

	max_x,max_val= hill_climbing(func,start)
	print(max_x,max_val)
