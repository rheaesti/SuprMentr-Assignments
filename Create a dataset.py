import pandas as pd

data = {
    "Study Hours": [1,2,3,4,5,6,7,8],
    "Marks": [30,40,50,60,70,75,85,90]
}

df = pd.DataFrame(data)
print(df)

'''
Study Hours	Marks
1	30
2	40
3	50
4	60
5	70
6	75
7	85
8	90

Features & Labels - 
Feature (Input): Study Hours
Label (Output): Marks

Relationship -
There is a positive relationship between study hours and marks.
As study hours increase, marks also increase.

'''

