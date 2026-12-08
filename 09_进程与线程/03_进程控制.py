"""
进程控制
"""
from concurrent.futures import ProcessPoolExecutor, as_completed

"""lock"""
# import os
# import time
# from multiprocessing import Process, Lock
#
# def speak(lock):
#     for index in range(10):
#         # 上锁：如果锁是空闲的，立刻上锁，继续往下执行；如果锁被别人拿着：当前进程会阻塞等待
#         lock.acquire()
#         print('好好', end='')
#         print('学习', end='')
#         print('天天', end='')
#         print('向上')
#         # 释放锁：acquire 和 release 必须成对出现，否则会永远卡住（死等）
#         lock.release()
#         time.sleep(1)
#
#
# def study(lock):
#     for index in range(15):
#         # with lock: 会自动完成两件事：
#         #   (1).进入前：自动执行 lock.acquire() 上锁
#         #   (2).离开后：自动执行 lock.release() 释放锁
#         # 好处：即便代码块里发生异常，也能保证释放锁，避免“卡死”
#         with lock:
#             print('A', end='')
#             print('B', end='')
#             print('C', end='')
#             print('D')
#         time.sleep(1)
#
# if __name__ == '__main__':
#     print('我是主进程中的【第一行】打印')
#     lock = Lock()
#     p1 = Process(target=speak, args=(lock,))
#     p2 = Process(target=study, args=(lock,))
#     p1.start()
#     p2.start()
#     print('我是主进程中的【最后一行】打印')


"""
join 控制
"""
# join 方法的作用：阻塞当前进程，等 join 前面的进程执行完，再继续往下执行。
# join(timeout)，其中 timeout 是可选参数，表示等多久，单位是秒。

# 注意点：
#   1.p.join() 不是让进程 p 等，而是让“执行这行 join 代码的那个进程”去等，等的是 p 这个进程。
#   2.当达到了 timeout 所指定的时间后，进程并不会终止，只是“不再等”了。
#   3.join 必须在 start 之后
# import os
# import time
# from multiprocessing import Process
#
# def speak():
#     for index in range(10):
#         print(f'我在说话{index}, 进程pid是:{os.getpid()}, 我的父进程是:{os.getppid()}')
#         time.sleep(1)
#
# def study():
#     for index in range(15):
#         print(f'我在学习{index}, 进程pid是:{os.getpid()}, 我的父进程是:{os.getppid()}')
#         time.sleep(1)
#
# if __name__ == '__main__':
#     print('我是主进程中的【第一行】打印')
#     p1 = Process(target=speak)
#     p2 = Process(target=study)
#     p1.start()
#     # 让主进程等 p1 5秒钟
#     p1.join(5)
#
#     p2.start()
#     # p1.join() # 让主进程等 p1 进程执行完毕后，主进程再继续执行。
#     # p2.join() # 让主进程等 p2 进程执行完毕后，主进程再继续执行。
#     print('我是主进程中的【最后一行】打印')


"""守护进程"""
# import os
# import time
# from multiprocessing import Process
#
#
# def monitor():
#     while True:
#         try:
#             with open('log.txt', 'r', encoding='utf-8') as file:
#                 lines = sum(1 for _ in file)
#         except FileNotFoundError:
#             lines = 0
#         print(f'我是【守护进程({os.getpid()})】，log.txt 共有{lines}行')
#         time.sleep(1)
#
#
# def test():
#     for index in range(30):
#         print(f'我是test({os.getpid()})')
#         time.sleep(1)
#
#
# if __name__ == '__main__':
#     print(f'我是主进程({os.getpid()})中的【第一行】代码')
#
#     p1 = Process(target=monitor, daemon=True)
#     p2 = Process(target=test)
#
#     p1.start()
#     p2.start()
#
#     # 向文件中写入数据
#     with open('log.txt', 'a', encoding='utf-8') as file:
#         for index in range(10):
#             file.write(f'尚硅谷{index}\n')
#             file.flush()
#             time.sleep(1)
#
#     print(f'我是主进程({os.getpid()})中的【最后一行】代码')


"""进程之间不共享内存"""
# 进程之间不共享内存，因此也就不共享任何变量。
# from multiprocessing import Process
# num = 100
# names = []
#
# def test1():
#     global num, names
#     num += 10
#     names.append('张三')
#     print(f'我是 test1 进程，操作之后的num是{num}，操作之后的names是{names}')
#
# def test2():
#     global num, names
#     num -= 10
#     names.append('李四')
#     print(f'我是 test2 进程，操作之后的num是{num}，操作之后的names是{names}')
#
# if __name__ == "__main__":
#     print('主进程中的【第一行】代码')
#     p1 = Process(target=test1)
#     p2 = Process(target=test2)
#
#     p1.start()
#     p2.start()
#
#     p1.join()
#     p2.join()
#     print('主进程中的【最后一行】代码', num, names)




