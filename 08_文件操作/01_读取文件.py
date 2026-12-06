# 第一步：创建『文件对象』
# 完整写法
# file = open(file='a.txt', mode='rt', encoding='utf-8')

# # 简写
# file = open('a.txt', 'rt', encoding='utf-8')
#
# # # 使用绝对路径读取
# # file = open('D:/test/atguigu.txt', 'rt', encoding='utf-8')
# #
# # # 读取二进制文件
# # file = open('a.txt', 'rb')
# #
# # 第二步：操作文件（读取）
# # 多次调用read去逐步读取文件
# r1 = file.read(2)
# r2 = file.read(3)
# r3 = file.read(4)
# r4 = file.read()
# print(r1, end='')
# print(r2, end='')
# print(r3, end='')
# print(r4, end='')
# #
# # 用循环配合多次read（对内存友好）
# while True:
#     result = file.read(10)
#     if result == '':
#         break
#     print(result, end='')
#
# # 第三步：关闭文件
# file.close()




# 第一步：创建『文件对象』
# file = open('a.txt', 'rt', encoding='utf-8')
#
# # 第二步：操作文件（读取）
# # 依次调用readline逐行读取
# r1 = file.readline()
# r2 = file.readline()
# r3 = file.readline()
# r4 = file.readline()
# print(r1.strip())
# print(r2.strip())
# print(r3.strip())
# print(r4.strip())
#
# # 通过循环配合readline逐行读取
# while True:
#     line = file.readline()
#     if line == '':
#         break
#     # print(line.strip())
#     print(line, end='')
#
# # 第三步：关闭文件
# file.close()


# # 第一步：创建『文件对象』
# file = open('a.txt', 'rt', encoding='utf-8')
#
# # 第二步：操作文件（读取）
# for line in file:
#     print(line, end='')
#
# # 第三步：关闭文件
# file.close()



# 第一步：创建『文件对象』
# file = open('a.txt', 'rt', encoding='utf-8')
#
# # 第二步：操作文件（读取）
# result = file.readlines()
# print(result)
#
# # 第三步：关闭文件
# file.close()


# 定义一个 Person 类，让其实例对象遵循：上下文管理器协议
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        print(f'我叫{self.name}，年龄是{self.age}')

    def __enter__(self):
        print('-----我是进入的逻辑-----')
        return self

    # 当 with 中的代码发生异常时，__exit__ 方法的返回值规则如下：
    #   🔸返回“真”：表示异常【已经】被处理，异常【不会】被继续抛出。
    #   🔸返回“假”：表示异常【没有】被处理，异常【会】被继续抛出。
    def __exit__(self, exc_type, exc_val, exc_tb):
        print('-----我是离开的逻辑-----')
        # exc_type  : 异常类型
        # exc_val   : 异常对象
        # exc_tb    : 异常追踪信息
        if exc_type:
            print(f'异常类型：{exc_type}')
            print(f'异常对象：{exc_val}')
            print(f'异常追踪信息：{exc_tb}')
        return True

# 1.计算 with 后面的表达式，得到一个『上下文管理器』。
# 2.调用『上下文管理器』的 __enter__() 方法，并将其返回值赋给 as 后面的变量。
# 3.执行 with 所管理的代码。
# 4.无论代 with 中的代码，是正常结束，还是发生异常，都会自动调用『上下文管理器』的 __exit__ 方法。

with Person('张三', 18) as p1:
    p1.speak()
    # p1.study()
    print(666)