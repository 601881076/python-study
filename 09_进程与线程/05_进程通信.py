"""进程通信"""
# import time
# from multiprocessing import Process, Queue
#
# # 子进程1：往队列里放数据
# def test1(q):
#     for index in range(5):
#         print(f'【test1】放入数据：{index}')
#         q.put(index)
#         time.sleep(0.5)
#
# # 子进程2：从队列里取数据
# def test2(q):
#     for index in range(5):
#         data = q.get()
#         print(f'【test2】取出数据：{data}')
#         time.sleep(1)
#
# if __name__ == '__main__':
#     q = Queue()
#
#     p1 = Process(target=test1, args=(q,))
#     p2 = Process(target=test2, args=(q,))
#
#     p1.start()
#     p2.start()
#
#     p1.join()
#     p2.join()


""" pipe 实现进程通信"""
# import time
# from multiprocessing import Process, Pipe
#
# # Pipe() 会返回两个连接对象，它们分别代表管道的两端。
# # duplex用于控制管道为单向还是双向，True表示双向，False表示单向
# con1, con2 = Pipe(duplex=True)
#
# # 单向 Pipe 的规则：con1只能发送，con2只能接收。
#
# def test1(con1):
#     time.sleep(2)
#     con1.send(100)
#     print('test1发送了100')
#
# def test2(con2):
#     data = con2.recv()
#     print(f'test2接收了{data}')
#
#
# if __name__ == '__main__':
#     con1, con2 = Pipe(duplex=True)
#     p1 = Process(target=test1, args=(con1,))
#     p2 = Process(target=test2, args=(con2,))
#
#     p1.start()
#     p2.start()
#
#     p1.join()
#     p2.join()