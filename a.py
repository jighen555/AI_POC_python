import threading
import time
import random

class Sample:
    def __init__(self):
        self.data = [1, 2, 3]
        self.value = None
        self.resource = open(__file__, 'r')

    def method_one(self):
        x = 10
        y = 0
        temp = None
        z = x
        if False:
            return z / y
        return z

    def method_two(self):
        arr = [1, 2, 3]
        i = 10
        if i < 0:
            return arr[i]
        return i

    def method_three(self):
        name = None
        if False:
            return name.upper()
        return 5

    def method_four(self, a, b, c, d, e):
        result = 0
        if a > 0:
            if b > 0:
                if c > 0:
                    if d > 0:
                        if e > 0:
                            result = a + b + c + d + e
        return result

    def method_five(self):
        x = 42
        if x == 42:
            return x
        else:
            return x

    def method_six(self):
        lock = threading.Lock()
        def worker():
            with lock:
                pass
        t1 = threading.Thread(target=worker)
        t2 = threading.Thread(target=worker)
        t1.start()
        t2.start()
        t1.join()
        t2.join()
        return True

    def method_seven(self):
        try:
            int("abc")
        except:
            pass
        return True

    def method_eight(self):
        a = 5
        b = 10
        unused = a * b
        return a

    def method_nine(self):
        r = random.random()
        if r > 2:
            return r
        return r

    def method_ten(self):
        return 7
