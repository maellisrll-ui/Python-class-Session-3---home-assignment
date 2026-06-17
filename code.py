import numpy as np
import random

#1. Convert HOURS to SECONDS
def hours_to_seconds(hours):
  return hours * 3600

  #or

def conv():
  h=int(input('put hours'))
  s=h*3600
  return s


#2. Given a list of numbers. write a program to turn every item of a list into its square
def square_list(numbers):
  arr=np.array(numbers)
  return arr ** 2

  #or

l1=[1,2,3]
i=0
for i in l1:
  print(i*i)


#3. Write a program to create a new string s3 made of the first char of s1, then the last char of s2.
    # Next, the second char of s1 and second last char of s2, and so on.
    # Any leftover chars go at the end of the result.
def interleave_strings(s1,s2):
  s3=""
  i,j = 0, len(s2) - 1
  while i < len(s1) and j >= 0:
    s3 += s1[i] + s2[j]
    i += 1
    j -= 1
  s3 += s1[i:] #leftover from s1
  s3 += s2[:j+1][::-1] #leftorver from s2 (reversed back)
  return s3
  print(interleave_strings('abc','xyz'))

  #or

s1='abc'
s2='xyz'
  #s3= azbycx
for i in range(len(s1)):
  print(i)
  print(s1[i])
  print (s2[len(s2)-1])



#4. Get the key of a minimum value from the given dictionary
def min_value_key(d):
  return min(d, key=d.get)

print(min_value_key({"a":5, "b":1, "c":3})) #"b"

#5. Write a program to calculate the sum of series up to n term. For example, if n =5 the series will become 1 + 11 + 111 + 1111 + 11111
def series_sum(n):
  terms=np.array([(10**i - 1) // 9 for i in range(1, n+1)])
  return int(np.sum(terms))

print(series_sum(5)) #12345

#6. Calculate multiplication of two random float numbers (generate random number first)
def random_float_multiplication():
  a, b= np.random.uniform(0, 10), np.random.uniform(0, 10)
  print (f"{a:.4f} x {b:.4f} = {a * b:.4f}")
  return a * b

random_float_multiplication()


