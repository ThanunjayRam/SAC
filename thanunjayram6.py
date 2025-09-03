fruit_type=input("Enter the fruit Type:").strip().title()
if fruit_type=="Oranges":
    print("oranges are $50 per kg")
elif fruit_type=="Apples":
    print("apples are $50 per kg")
elif fruit_type=="Bananas":
    print("bananas are $50 per kg")
elif fruit_type=="Cherries":
    print("cherries are $50 per kg")
else:
    print(f' sorry,we are out of {fruit_type}')
