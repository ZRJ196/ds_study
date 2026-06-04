x=3*4
y=5/6
z=1+2
a=[1,2,3]
print(a[0]);print(a[-1])#print函数后面有一个隐藏的end=\n默认换行
print(a[0],a[1],end=' ')#末尾不换行
print(a[0],a[1],sep=',')#改变间隔样式
s=input('please enter a number')
type(x)#type函数用于检测数据类型
s1="O"
s1+="I-Wiki"
"OI"in s1#检测子串
len(s1)#表示s1的长度
s2="""感谢阅读
...欢迎贡献
"""#三重引号可以跨行输入字符串
#字符串可以切片 s[左闭索引：右开索引：步长]
#不写左索引即从头开始 不写右索引即到尾结束 特别的 s[::-1]表示反转字符 但原字符不变
#str() 数字转字符串 int() float()字符串转数字
nums1=[0,1,2]#创建列表list类型 直接跟nums1打印
nums2=[4,5,6];nums2
nums2[1]=9#索引修改
nums2.append(12)#尾插
nums2.insert(0,1)#定点插入
nums2.remove(1);nums2#删除第一个出现的该元素 如果没有返回错误
len(nums2)#查询长度
nums2.reverse();nums2#倒置
sorted(nums2);nums2#排序,但原表不变
nums2.sort();nums2#排序，原表改变
nums2.count(1)#计算该元素的个数
nums2.index(4)#返回该元素第一次出现的索引 若无则返回错误
nums2.clear()#清除
lst=[1,'1']+["s",0]
#list中in只支持单个元素查找
lst*=2#表示把lst复制一份后拼到尾部
del lst[4:]#删除索引4开始后的元素
lst2=list(range(65,70))#建立一个从65到69的list range生成自然数 左闭右
lst2=[chr(x)for x in lst2]#将lst2中的数字按照ascll码值转换为字符型
sa=" ".join(lst2);s#用空字符串拼接列表元素获得新字符串
list(sa)#字符串生成字符列表
vis=[[0]*3]*3#开一个二维数组
#给数字 字符串这样的不可变类型赋新值时创建了新对象 但list这样的可变类型没有创建新对象
#因此对二维数组某位赋值会影响其他位 把二维数组赋给其他值也会影响其他值
#用列表推导式可以解决 
s3=[[0]*3 for _ in range(3)]#用不到循环计数变量时用_代替
print("我叫{}，今年{}岁".format("zrj",19))#format格式化输出
into_zrj=["zrj",19]
print("我叫{}，今年{}岁".format(*into_zrj))
#split()函数类似c++的getline()函数 默认按空格分割
sv=input("请输入一串数字");s
asv=sv.split();asv
asv=[int(x) for x in asv];asv
print(sum(asv)/len(asv))
#for循环
fruits=["apple","pear","watermelon"]
for fruit in fruits:
    print(f"I like to eat{fruit}")
for i in range(5):
    print(i)
word="python"
for cha in word:
    print(cha,end=" ")
score={"小米":90,"小明":100,"小伟":95}
#默认遍历键
for name in score:
    print(name)
for val in score.values():
    print(val)
for name,val in score.items():
    print(f"{name}成绩：{val}")
#while
i=1
while i<=5 :
    print(i)
    i+=1
target = 6  # 要猜的目标数字
print("开始猜数字游戏（1-10），猜中为止！")
while True:
   guess=int(input("请输入一个数字"))
   if guess==target:
    print("猜对了")
    break
   elif guess<target:
       print("小了")
   else:
       print("大了")
#内置容器 tuple元组 即不可变列表 dict字典 类似c++中的map,用于存放键值对 set集合
tup=tuple([[1,2],3])
tup[0].append(0)
dic={"key":"val"}
print(dic["key"])
dic["key"]="cal"
#函数
def add(a,b):
    return a+b
def swap_ab(a,b):
    a+=b
    b,a=a,b
    return a,b
#内置库用法
import math
print(math.sqrt(16))
import datetime
now=datetime.datetime.now()
print(now)


     
   

 
