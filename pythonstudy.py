class Car:
    """
    Car class
    Author : Jaeho
    """

    car_count = 0 # class의 static 변수. class 전체에서 유지됨
    price_per_raise = 1.0

    # 생성자
    def __init__ (self, company, details):
        self._company = company
        self._details = details
        Car.car_count += 1

    ## self를 인자로 받는 instance methods
    # print(instance) 하면 출력
    def __str__(self):
        return 'str : {} - {}'.format(self._company, self._details)
    
    # print(instance) 했는데 __str__이 정의 안되어 있으면 출력. repr(representation)이 좀 더 개발자가 보는 description느낌
    def __repr__(self):
        return 'repr : {} - {}'.format(self._company, self._details)
    
    # del car1 하면 실행
    def __del__(self):
        Car.car_count -= 1

    ## class method
    @classmethod
    def raise_prise(cls, per):  # cls에서 Class 자체를 호출
        if per<=1:
            print('Please enter 1 or more')
            return
        cls.price_per_rasie = per
        print('price increased')

    ## static method : 특별한 파라미터를 전부 안 받음 -> 유연성 높음
    @staticmethod
    def is_bmw(inst):
        if inst._company == 'BMW':
            return "This car is BMW"
        else:
            return "This car is not BMW"

    
car1 = Car('Ferrari', {'color':'White', 'horsepower':400, })

print(car1.__class__)   # 어떤 class의 instance인가
print()
print(car1.__dict__)    # instance의 namespace 모두 출력
print()
print(dir(car1))        # 호출 가능한 methods & attributes
print()
print(id(car1))         # 인스턴스 고유의 id 값
print()
print(car1.__doc__)     # docstring (class 정의 바로 밑의 주석을 보여줌)

Car.raise_prise(1.4)
print()

# Generator 생성 : 최소한의 메모리로, 한 번에 한개의 항목을 생성
chars = "sdf@(#pxmabq"
# generator 생성
tuple_g = (ord(s) for s in chars)
print(type(tuple_g))
print(next(tuple_g))
print(next(tuple_g))
print(next(tuple_g))

# generator 생성
for s in ('%s' % c + str(n) for c in ['A', 'B', 'C', 'D'] for n in range(1,21)): # '%s' % c 는 str(c) 와 같음
    print(s)


# 2차원 list 생성방법
marks1 = [['~']*3  for _ in range(4)]
marks2 = [['~']*3 ] *4
print(marks1)
print(marks2)
print()
marks1[0][1] = 'X'
marks2[0][1] = 'X'
print(marks1) # 이 때는 0,1만 바뀜
print(marks2) # 이 때는 (0,1), (1,1), (2,1), (3,1)이 다 바뀜. 하나의 id값이 복사되었기 때문에 같은 id임 (shallow copy) 
print([id(i) for i in marks1])
print([id(i) for i in marks2])

# unpacking
x, y, *rest = range(10)
print(x, y, rest)

# sorted : 정렬 후 새 객체 반환
f_list = ['orange', 'apple', 'mango', 'papaya', 'lemon', 'strawberry', 'coconut']
print('sorted - ', sorted(f_list))
print('sorted - ', sorted(f_list, key=len))
print('sorted - ', sorted(f_list, key=lambda x:x[-1], reverse=True))

# sort: 정렬 후 객체 직접 변경
print('sort - ', f_list.sort(), f_list)
print('sort - ', f_list.sort(key=len, reverse=True), f_list)
print()

# hash (immutable(불변형)은 hash값을 확인 가능)
t1 = (10, 20, (3,4,5))
print(hash(t1))
print()

# setdefault (이게 더 빠름)
source = (
    ('k1', 'val1'),
    ('k1', 'val2'),
    ('k2', 'val3'),
    ('k2', 'val4'),
    ('k2', 'val5'))
new_dict = {}
for k, v in source:
    new_dict.setdefault(k, []).append(v)

# immutable dict
from types import MappingProxyType
d = {'key1' : 'value1'}
d_frozen = MappingProxyType(d)
print(d_frozen, id(d_frozen))

# immutable set
s = frozenset({'Apple', 'Orange', 'Apple', 'Kiwi'})

# 선언 최적화 (파이썬 인터프리터가 바이트 코드 실행. 실행 순서 볼 수 있음
from dis import dis
print('-----')
print(dis('{10}'))
print('-----')
print(dis('set([10])'))
