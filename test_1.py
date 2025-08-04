import pytest
def add(a,b):
    return a+b;

def setup_module():#模块开始前执行,模块执行就执行一次
    print("setup_module函数");

def teardown_module():#模块结束后执行,模块执行就执行一次
    print("teardown_module函数");

def setup_function():#模块级测试函数执行前执行,测试函数执行一次就执行一次
    print("setup_function函数");

def teardown_function():#模块级测试函数执行后执行,测试函数执行一次就执行一次
    print("teardown_function函数");

def test_addc():
    assert add(3,4)==6;

def test_addd():
    assert add(6,8)==14;

class TestAdd:

    @classmethod
    def setup_class(cls):#类执行前执行一次,类执行一次就执行一次
        print("setup_class函数");

    @classmethod
    def teardown_class(cls):#类执行后执行一次,类执行一次就执行一次
        print("teardown_class函数");

    def setup_method(self):#测试函数前执行,测试函数执行一次,就执行一次
        print("setup_method函数");

    def teardown_method(self):#测试函数后执行,测试函数执行一次,就执行一次
        print("teardown_method函数");

    def test_add(self):
        assert add(1,2)==3;

    def test_addb(self):
        assert add(1, 5) == 3;
