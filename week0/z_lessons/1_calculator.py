#Take x and y values from user, use int(variable) to translate str to int (input default is str)
x = float(input ("What's x? "))
y = float(input ("What's y? "))

#Sum the numbers
z = x + y

#Print sum, ":," is for putting commas for every third number to make it into a real number when going to thousands
#1,000 vs 1000
#:.2f is for the decimal places round to nearest hundredths
#Combination of :, and :.2f
print(f"{z:,.2f}")
