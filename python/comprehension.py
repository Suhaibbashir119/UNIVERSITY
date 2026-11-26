marks=[34,64,54,98]
marks2=[]

for m in marks:
    marks2.append(m**2)

print(marks2)    

marks2=[m**2 for m in marks]
print(marks2)

marks2=["pass" if m>45 else "fail" for m in marks]
print(marks2)

marks_dict = {m: "pass" if m > 45 else "fail" for m in marks}
print(marks_dict)

marks_set = {m**2 for m in marks}
print(marks_set)

# A tuple comprehension uses a generator expression wrapped in tuple().
marks_tuple = tuple(m**2 for m in marks)
print(marks_tuple)

filtered_marks = [m for m in marks if m > 45]
print(filtered_marks)

squared_marks = [m**2 for m in marks]
print(squared_marks)

results = ["pass" if m > 45 else "fail" for m in marks]
print(results)

mark_pairs = [(first, second) for first in marks for second in marks if first < second]
print(mark_pairs)