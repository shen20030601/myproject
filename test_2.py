import pytest
import yaml
def add(a,b):
    return a+b;
files=open("yaml1.yaml","r",encoding="utf-8");
datay=yaml.load(files,Loader=yaml.FullLoader);

class TestAdd:
    @pytest.mark.parametrize("datax",datay)
    def test_addx(self,datax):
        assert add(datax['a'],datax['b']) ==datax['c'] ;

