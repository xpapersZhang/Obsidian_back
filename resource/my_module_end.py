# my_module.py
import numpy as np
import matplotlib.pyplot as plt


#phthon3  print测试


print("Hello, World!")


# Python3 列表测试

list1 = ['Google', 'Runoob', 1997, 2000]
list2 = [1, 2, 3, 4, 5 ]
list3 = ["a", "b", "c", "d"]
list4 = ['red', 'green', 'blue', 'yellow', 'white', 'black']
print(list1)

# python  max函数函数
#!/usr/bin/python3

a = 4
b = 5

def max(a, b):
    if a > b:
        return a
    else:
        return b

def max1(a, b):
    if a > b:
        return a
    else:
        return b


def maxtrix1():
    # 创建一个1x2维的矩阵并设置初始值为[1, 2]
    matrix = np.array([[1, 2]])
    # plt.plot(matrix)
    # plt.show()
    return matrix

def maxtrix2():
    # 创建一个1x2维的矩阵并设置初始值为[1, 2]
    matrix = 10
    return matrix

def maxtrix3():
    a=9;
    return a

print(max(a, b))
print(max1(a, b))
print(maxtrix1())
print(maxtrix2())
print(maxtrix3())