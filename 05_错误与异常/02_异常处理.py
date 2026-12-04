"""
异常处理
"""

"""
初级异常处理
核心规则如下：
1. 将可能出现异常的代码放在try中，出现异常后的处理代码写在except中。
2. 如果try中的代码出现异常，那try中的后续代码不会执行，并自动跳转到except中。
3. 如果try中的代码没有异常，那except中的代码就不会执行。
4. 无论是否发生异常，try-except后面的代码都会继续执行。
5. 直接写except捕获到Python中所有的异常 ———— 实际开发中不推荐这样做。
"""

# print('欢迎使用本程序')
# try:
#     a = int(input('请输入第一个数：'))
#     b = int(input('请输入第二个数：'))
#     result = a / b
#     print(f'{a}除以{b}的结果是：{result}')
# except:
#     print('抱歉，程序出现了异常！')
# print('*******我是后续的其它逻辑1*******')
# print('*******我是后续的其它逻辑2*******')

"""
捕获指定的类型的异常
"""
# print('欢迎使用本程序')
# try:
#     a = int(input('请输入第一个数：'))
#     b = int(input('请输入第二个数：'))
#     result = a / b
#     print(f'{a}除以{b}的结果是：{result}')
# except ZeroDivisionError:
#     print('程序异常：0不能作为除数！')
# except ValueError:
#     print('程序异常：您输入的必须是数字！')
# print('*******我是后续的其它逻辑1*******')
# print('*******我是后续的其它逻辑2*******')

"""
多个 except
多个except从上往下匹配，匹配成功后不再向下匹配。
"""
# print('欢迎使用本程序')
# try:
#     a = int(input('请输入第一个数：'))
#     b = int(input('请输入第二个数：'))
#     print(x)
#     result = a / b
#     print(f'{a}除以{b}的结果是：{result}')
# except ZeroDivisionError:
#     print('程序异常：0不能作为除数！')
# except ValueError:
#     print('程序异常：您输入的必须是数字！')
# except Exception:
#     print('程序异常!')
# print('*******我是后续的其它逻辑1*******')
# print('*******我是后续的其它逻辑2*******')

"""
获取异常的具体信息
备注：通过e变量，可以获取异常相关的信息，也可以借助traceback去格式化异常信息。
"""
# print('欢迎使用本程序')
# try:
#     a = int(input('请输入第一个数：'))
#     b = int(input('请输入第二个数：'))
#     print(x)
#     result = a / b
#     print(f'{a}除以{b}的结果是：{result}')
# except ZeroDivisionError:
#     print('程序异常：0不能作为除数！')
# except ValueError:
#     print('程序异常：您输入的必须是数字！')
# except Exception as e:
#     print(f'⚠程序异常，异常信息：{e}')
#     print(f'⚠程序异常，异常类型：{type(e)}')
#     print(f'⚠程序异常，异常参数：{e.args}')
#     print(f'⚠程序异常，异常的文件：{e.__traceback__.tb_frame.f_code.co_filename}')
#     print(f'⚠程序异常，异常的具体行数：{e.__traceback__.tb_lineno}')
#     # 通过 traceback 来回溯异常
#     import traceback
#     print(traceback.format_exc())
# print('*******我是后续的其它逻辑1*******')
# print('*******我是后续的其它逻辑2*******')

"""
一个 except 捕获不同的异常
"""
#
# print('欢迎使用本程序')
# try:
#     a = int(input('请输入第一个数：'))
#     b = int(input('请输入第二个数：'))
#     print(x)
#     result = a / b
#     print(f'{a}除以{b}的结果是：{result}')
# except (ZeroDivisionError, ValueError, Exception) as e:
#     if isinstance(e, ZeroDivisionError):
#         print('程序异常：0不能作为除数！')
#     elif isinstance(e, ValueError):
#         print('程序异常：您输入的必须是数字！')
#     else:
#         print(f'程序异常：{e}')
# print('*******我是后续的其它逻辑1*******')
# print('*******我是后续的其它逻辑2*******')

"""
完整写法
1. try：尝试去做可能会出现异常的事情。
2. except：出现异常时的处理（出现异常时怎么补救）。
3. else：如果一切顺利（没有异常出现）要做的事。
4. finall：无论有没有异常，都要做的事。
"""

# print('欢迎使用本程序')
# try:
#     a = int(input('请输入第一个数：'))
#     b = int(input('请输入第二个数：'))
#     result = a / b
#     print(f'{a}除以{b}的结果是：{result}')
# except (ZeroDivisionError, ValueError, Exception) as e:
#     if isinstance(e, ZeroDivisionError):
#         print('程序异常：0不能作为除数！')
#     elif isinstance(e, ValueError):
#         print('程序异常：您输入的必须是数字！')
#     else:
#         print(f'程序异常：{e}')
# else:
#     print('挺好的，try中的代码没有任何异常！')
# finally:
#     print('无论有没有异常，我的计算都结束了！')
# print('*******我是后续的其它逻辑1*******')
# print('*******我是后续的其它逻辑2*******')

"""
手动抛出异常
当程序遇到不符合预期情况时，可以使用raise语句手动触发（抛出）异常。
"""
# print('欢迎使用年龄判断系统')
# try:
#     age = int(input('请输入你的年龄：'))
#     if 18 <= age <= 120:
#         print('成年')
#     elif 0 <= age < 18:
#         print('未成年')
#     else:
#         # print('输入的年龄有误！（年龄应该为0~120的整数）')
#         raise ValueError('年龄应该为0~120的整数') # 这里抛出异常,下面捕获异常
# except Exception as e:
#     print(f'程序异常：{e}')


"""
异常的传递机制
1. 如果异常没有被当前代码块所捕获处理，那该异常就会沿着调用链，逐层传递给其调用者。
2. 如果所有调用者，都没有捕获该异常，那最终程序将因【未处理异常】而意外终止。
"""
# def test1():
#     print('******test1开始******')
#     result = '100' + 100
#     print('******test1结束******')
#
# def test2():
#     print('******test2开始******')
#     try:
#         test1()
#     except Exception as e:
#         print(f'程序异常：{e}')
#     print('******test2结束******')
#
# def test3():
#     print('******test3开始******')
#     test2()
#     print('******test3结束******')
#
# test3()


"""
自定义异常类
1. 由开发人员自己定义一个异常类，用来表示代码中“更具体、更有业务含义”的异常。
2. 具体规则：定义一个类（类名通常以Error结尾），继承Exception类或它的子类。
"""
# class SchoolNameError(Exception):
#     def __init__(self, msg):
#         super().__init__('【校名异常】' + msg)
#
# def check_school_name(name):
#     if len(name) > 10:
#         raise SchoolNameError('学校名过长')
#     else:
#         print('学校名是合法的')
#
# try:
#     check_school_name('atguiguuuuuuuuuuuuuuu')
# except SchoolNameError as e:
#     print(f'程序异常：{e}')