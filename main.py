# a = "Hello how are you"

# print(a[6:9:])
# print(a[:5:])
# # print(a[-1:-4:-1])


s = (int(input("Enter a number your want to reverse :- ")));

temp = s;
rev = 0;

while(s > 0):
  rev = rev * 10 + s % 10
  s //= 10;

if(rev == temp): 
  print("palindrome");
else:
  print("not");