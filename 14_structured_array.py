import numpy as np

student = np.array(
    [('AAA', 19, 'A'),
     ('BBB', 20, 'B'),
     ('CCC', 21, 'C')],
    dtype=[
        ('NAME', 'U20'),
        ('AGE', 'i4'),
        ('GRADE', 'U2')
    ]
)

print("student details")
print(student)

print("name:", student['NAME'])
print("age:\n", student['AGE'])
print("grade:\n", student['GRADE'])

student['GRADE'][1] = 'A'

print("after modification:")
print(student)
