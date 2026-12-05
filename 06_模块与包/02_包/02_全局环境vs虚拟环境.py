"""
● 什么是环境？ —— 所谓环境就是指：python 解释器 + 依赖包。
● Python 环境分类两种，分别是全局环境（系统环境）、虚拟环境。
所有项目共用全局环境容易互相影响和干扰，虚拟环境可以解决这个问题，二者结构如下图：
1. 图中的 Python 安装目录中的文件，构成了全局环境（系统环境）。
2. 图中的.venv中的文件构成了虚拟环境。
3. 虚拟环境有自己独立的一套：Python 解释器、pip 命令、第三方依赖包，不和其它项目产生干扰。
4. 虚拟环境和全局环境共用的东西，只有标准库。

"""

"""
在cmd中不做任何处理，直接通过pip安装的包，都是安装在了全局环境中，
如果想在虚拟环境中安装包，需要切到虚拟环境目录后，通过activate命令切换到虚拟环境。

备注：使用deactivate可以退出虚拟环境。

1. 进入项目的 .venv/Scripts/ 目录
2. 执行 activate 命令切换到虚拟环境
"""

"""
使用虚拟环境的第三方包
"""
from faker import Faker

f = Faker("zh_CN")
print(f.name())
print(f.address())
print(f.phone_number())

import jieba
result = jieba.lcut('南京市长江大桥')
print(result)

# 使用安装在当前虚拟环境中的第三方包cn2an
import cn2an
print(cn2an.cn2an('九千七百四十三'))
