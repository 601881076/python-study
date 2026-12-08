# GIL锁和编码时使用的 Lock 和 Rlock 不是同一个东西。
# Lock 和 Rlock是业务层面的锁，目标是：让业务逻辑别出错
# Rlock示例1：让打印是完整的

import time
from threading import Thread, RLock,current_thread
# def show_info1(lock):
#     for index in range(10):
#         with lock:
#             print('尚', end='')
#             print('硅', end='')
#             print('谷')
#
# def show_info2(lock):
#     for index in range(10):
#         with lock:
#             print('at', end='')
#             print('gui', end='')
#             print('gu')
#
# if __name__ == '__main__':
#     lock = RLock()
#     t1 = Thread(target=show_info1, args=(lock,))
#     t2 = Thread(target=show_info2, args=(lock,))
#     t1.start()
#     t2.start()

# Rlock示例2：不要让两个窗口卖出同一张票
# current = 1
#
# def sale(lock):
#     global current
#     while True:
#         with lock:
#             if current <= 20:
#                 print(f'{current_thread().name}出售了第{current}张票！')
#                 current += 1
#             else:
#                 print('票已售空')
#                 break
#         time.sleep(0.3)
#
# if __name__ == '__main__':
#     lock = RLock()
#     t1 = Thread(target=sale, name='窗口1', args=(lock,))
#     t2 = Thread(target=sale, name='窗口2', args=(lock,))
#     t3 = Thread(target=sale, name='窗口3', args=(lock,))
#     t1.start()
#     t2.start()
#     t3.start()