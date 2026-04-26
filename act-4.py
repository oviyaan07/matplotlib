import matplotlib.pyplot as plt

names=["sanjay","rahul","karan","ria","puja","rohan","ali","kumar"]
marks=[35,50,20,45,50,20,30,10]
mp=[]
for i in marks:
    percentage=(i/50)*100
    mp.append(percentage)
print(mp)
def markslinechart():
    plt.plot(names,marks)
    plt.title("student marks graph")
    plt.xlabel("student names")
    plt.ylabel("student marks")
    plt.show()
markslinechart()
def percentagebarchart():
    plt.bar(names,mp)
    plt.title("percentage bar graph")
    plt.xlabel("student name")
    plt.ylabel("student marks")
    plt.show()
percentagebarchart()