# .   Creates a list of numbers from 1 to 10.
# 2.   Extracts the first five elements from the list.
# 3.   Reverses these extracted elements.
# 4.   Prints both the extracted list and the reversed list
list_=[1,2,3,4,5,6,7,8,9,10]
print("original list:",list_)
extract_=list_[0:5]
print("extracted first five elements:",extract_)
reversed_=extract_[::-1]
print("reversed extracted list:",reversed_)