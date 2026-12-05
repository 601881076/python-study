"""
# 该文件暂时留白，不编写任何代码，后面会对该文件详细讲解

1. __init__.py 是包的初始化文件，在包被导入时，__init__.py 会被自动调用
2. __init__.py 中可以编写一些包的初始化逻辑
3. __init__.py 中所定义的内容，会被 from 包名 import * 形式全部引入
4. __init__.py 中也可以使用 __all__ 来控制包中的哪些模块可以被from 包名 import *引入
"""
# from . import order, pay 通过import 包名形式进行引入



# __all__ = ['order', 'pay']

