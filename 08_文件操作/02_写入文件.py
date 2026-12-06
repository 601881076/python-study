# with open('b.txt', 'wt', encoding='utf-8') as file:
#     file.write('你好')


# with open('demo.txt', 'xt', encoding='utf-8') as file:
#     file.write('你好')


# with open('a.txt', 'at', encoding='utf-8') as file:
#     file.write('你好')


# import time
# with open('demo.txt', 'at', encoding='utf-8') as file:
#     file.write('你好1')
#     file.write('你好2')
#     file.flush()
#     time.sleep(10)
#     file.write('你好3')
#     file.write('你好4')

# with open('a.txt', 'rt+', encoding='utf-8') as file:
#     # seek(offset, whence)方法：用于改变文件对象指针的位置，参数说明如下：
#     #   offset：偏移量，要移动多少距离
#     #   whence：参考点，从哪里开始计算偏移，有三种取值：
#     #       0：从文件开头计算（默认值）
#     #       1：从当前位置计算
#     #       2：从文件末尾计算
#     #  注意：在文本模式下，不要随意去定位中文字符位置，否则可能破坏文件编码。
#     file.seek(0, 0)
#     file.write('你好')

# with open('a.txt', 'wt+', encoding='utf-8') as file:
#     file.write('你好')
#     file.seek(0, 0)
#     result = file.read()
#     print(result)

# with open('demo3.txt', 'xt+', encoding='utf-8') as file:
#     file.write('你好')
#     file.seek(0, 0)
#     result = file.read()
#     print(result)

# with open('a.txt', 'at+', encoding='utf-8') as file:
#     file.write('你好')
#     file.seek(0, 0)
#     result = file.read()
#     print(result)