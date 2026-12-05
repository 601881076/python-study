"""
以上引入方式，都可以用于引入子包，只需要在包名的后面跟上子包名即可，
在trade包中创建一个子包hello，其中包含h1模块：
└── trade/
    └── hello/
         ├── __init__.py
         └── h1.py
    ├── __init__.py
    ├── order.py
    └── pay.py
    └── demo.py
"""

from trade.hello.h1 import say_hello

say_hello()