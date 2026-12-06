"""


"""

# def demo():
#     print('demo函数开始执行了')
#     print(100)
#     yield
#     a = 200
#     print(a)
#
# d = demo()
# print(d)


# def demo():
#     print('demo函数开始执行了')
#     print(100)
#     yield '我是第1个yield所返回的数据'
#     a = 200
#     print(a)
#     yield '我是第2个yield所返回的数据'
#     b = 300
#     print(b)
#     return '尚硅谷'
#
# d = demo()
# r1 = next(d)
# print(r1)
# r2 = next(d)
# print(r2)
# # next(d)
# try:
#     next(d)
# except StopIteration as e:
#     print(e)

# def demo():
#     print('demo函数开始执行了')
#     print(100)
#     yield '我是第1个yield所返回的数据'
#     a = 200
#     print(a)
#     yield '我是第2个yield所返回的数据'
#     b = 300
#     print(b)
#     return '尚硅谷'
#
# d = demo()
# # 验证：生成器对象d，和迭代器一样，也拥有：__iter__  和 __next__ 方法
# print(hasattr(d, '__iter__'))
# print(hasattr(d, '__next__'))
#
# # 验证：生成器对象的__iter__方法，和迭代器一样，返回的也是自身
# result = iter(d)
# print(result == d)
#
# # for循环遍历生成器
# for item in d:
#     print(item)

# for循环背后的逻辑
# gen = iter(d)
# while True:
#     try:
#         value = next(gen)
#         print(value)
#     except StopIteration:
#         break



# region
# def create_car(total):
#     for index in range(1, total + 1):
#         yield f'我是第{index}台车'
#
# # cars是生成器对象
# cars = create_car(5)
#
# # 调用一次cars的__next__方法，就会得到一台车
# c1 = next(cars)
# print(c1)
# c2 = next(cars)
# print(c2)
# c3 = next(cars)
# print(c3)
# c4 = next(cars)
# print(c4)
# c5 = next(cars)
# print(c5)

# for car in cars:
#     print(car)
# endregion


# def demo():
#     nums = [10, 20, 30, 40]
#     yield from nums
#
# d = demo()
# r1 = next(d)
# print(r1)
# r2 = next(d)
# print(r2)
# r3 = next(d)
# print(r3)
# r4 = next(d)
# print(r4)
#
# for item in d:
#     print(item)

# def demo():
#     print('demo函数开始执行了')
#     print(100)
#     a = yield '我是第1个yield所返回的数据'
#     print(a)
#     b = yield '我是第2个yield所返回的数据'
#     print(b)
#     return '尚硅谷'
#
# d = demo()
# r1 = next(d) # 此处等价于 d.send(None)
# print(r1)
# r2 = d.send(666)
# print(r2)
# try:
#     d.send(888)
# except StopIteration as e:
#     print(e)

# class Person:
#     def __init__(self, name, age, gender, address):
#         self.name = name
#         self.age = age
#         self.gender = gender
#         self.address = address
#         self.__attr = [name, age, gender, address]
#
#     def __iter__(self):
#         yield self.name
#         yield self.age
#         yield self.gender
#         yield self.address
#         # yield from self.__attr
#
# p1 = Person('张三', 18, '男', '北京昌平')
# # 目标：
# for attr in p1:
#     print(attr)


# def fibo(total):
#     pre = 1
#     cur = 1
#
#     for index in range(total):
#         if index < 2:
#             yield 1
#         else:
#             value = pre + cur
#             pre = cur
#             cur = value
#             yield value
#
# f1 = fibo(10)
#
# for item in f1:
#     print(item)

# def fibo(total):
#     pre = 1
#     cur = 1
#
#     for index in range(total):
#         if index < 2:
#             yield 1
#         else:
#             value = pre + cur
#             pre = cur
#             cur = value
#             yield value
#
# f1 = fibo(10)
#
# result = set(f1)
# print(result)


nums = [10, 20, 30, 40]

# 列表推导式
result1 = [n * 2 for n in nums]
print(result1)

# 生成器表达式（和列表推导式很像，不要搞混）
result2 = (n * 2 for n in nums)

for item in result2:
    print(item)