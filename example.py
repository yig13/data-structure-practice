import Tools

test_str1 = "()[]"


# 括号匹配
def func1(str1):
    s = Tools.Stack()
    for x in str1:
        if x in '([{':
            s.push(x)
        else:
            if s.empty():
                return False
            elif match(s.peek(), x):
                s.pop()
            else:
                return False
    if s.empty():
        return True
    else:
        return False


def match(left, right):
    if left + right in ['()', '[]', '{}']:
        return True
    else:
        return False


# 16以下进制转换
def func2(num, base):
    digits = '0123456789ABCDEF'
    s = Tools.Stack()
    while num > 0:
        s.push(num % base)
        num = num // base
    bin_string = ''
    while not s.empty():
        bin_string = bin_string + digits[s.pop()]
    return bin_string


if __name__ == '__main__':
    print(func1(test_str1))
    print(func2(122,16))
