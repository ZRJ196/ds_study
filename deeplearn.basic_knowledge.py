# %%
import matplotlib
matplotlib.use('TkAgg')
matplotlib.rcParams['interactive'] = False  # 关闭交互模式，避免IPython线程检查
matplotlib.rcParams['backend'] = 'TkAgg' 
import torch
import os
import pandas as pd
import numpy as np
from torch.distributions import multinomial
from d2l import torch as d2l
#数据操作
x=torch.arange(12)#创建一个行向量，包含从0开始的十二个整数
x.shape#shape属性表示一个维度的元素个数
x.numel()#表示张量的元素个数
X=x.reshape(3,4)#不改变元素的情况下改变张量形状，比如把12个元素的一维向量改为三行四列的二维向量
x1=torch.zeros(2,3,4)
x2=torch.ones(2,3,4)#创建全0 全1张量
x3=torch.randn(3,4)#在标准差为1 均值为0的正太分布中取样得到二维数组
x4=torch.tensor([1,2,4,8])
x5=torch.tensor([2,2,2,2])
x4+x5,x4-x5,x4*x5,x4/x5,x4**x5#**表示幂运算
x6=torch.exp(x5)#指数运算
#张量的连结，类似两个分块矩阵合并    deep learning 默认32位浮点型 dtype指定数据类型
x7=torch.arange(12,dtype=torch.float32).reshape(3,4)#快速创建二维向量
x8=torch.tensor([[2.0, 1, 4, 3], [1, 2, 3, 4], [4, 3, 2, 1]])
#连结
torch.cat((x7,x8),dim=0)
torch.cat((x7,x8),dim=1) #dim 为0表示行连结，为1表示列连结
x7==x8 #判断对应位置是否相等 得到一个bool类型的张量
x8.sum()#求和得到单元素张量
#广播机制 在两个张量形状不同时 通过复制使得形状相同
a=torch.arange(3).reshape(3,1)
b=torch.arange(2).reshape(1,2)
print(a+b)#发现打印a+b 事实上是把矩阵a的列复制，矩阵b的行复制，使得二者形状相同再相加
#索引与python相同
# x[1,2]表示索引为1，2的元素  x[0:2,3:4]表示第一行到第二行，第四列到第五列的所有元素
#全切片操作 z[:] 表示只选中张量的所有元素，但不改变内存地址，可以节省内存
z=torch.zeros_like(x4) #按照x4的 shape dtype device 申请一块内存并让z指向它
z[:]=x4+x5#全切片操作计算
x4+=x5#如果不再使用x4 就可以这么写
#将大小为1的张量转换为python标量
x9=torch.tensor([1])
x9.item(),float(x9)#都可以


#数据预处理
os.makedirs(os.path.join('..','data'),exist_ok=True)#..表示当前代码文件的上一级文件，os.path用于拼接路径，这样得到了上级路径/data
#exist_ok 如果目标文件夹存在 不报错 直接创建 False时如果已存在文件会报错 os.makedirs是按照给定路径创建多层文件夹
data_file=os.path.join('..','data','house_tiny.csv')#拼接路径 上级/data/house_tiny.csv
with open(data_file,'w') as f:#with 语句中的文件操作结束后会自动关闭文件 open(文件路径，打开模式) w表示以写入模式打开 f的文件对象名
    f.write('NumRooms,Alley,Price\n')#write函数是写入 NA表示空
    f.write('NA,Pave,127500\n')
    f.write('2,NA,106000\n')
    f.write('4,NA,178100\n')
    f.write('NA,NA,140000\n')
data=pd.read_csv(data_file)#read_csv函数是把csv文件转换为二维表格
print(data)
 #处理缺失值
inputs,outputs=data.iloc[:,0:2],data.iloc[:,2]#iloc表示位置索引
inputs=inputs.fillna(inputs.mean(numeric_only=True))#mean函数用于计算一列的的均值，fillna函数填充NA位置
inputs = pd.get_dummies(inputs, dummy_na=True)#get_dummies函数把离散型分类列按照类别转换为哑变量列（0/1）dummy_na为真则NA是独立的
 #转换为张量格式
x10=torch.tensor(inputs.to_numpy(dtype=float)) #tensor函数创建张量（可以接收numpy) to_numpy函数将pandas创建的二维表格转换为numpy数组

#线性代数
A=torch.arange(20).reshape(5,4)
B=A.T#表示A的转置
C=A.clone()#通过分配内存将A的副本赋给C
A+C#表示对应位相加
A*C#表示对应位相乘
A+2#表示每一位加2
A.sum(axis=0)#axis=0时 每一列求和 为1时每一行求和得到向量
A.float().mean()#求平均 也可以指定维度
A.cumsum(axis=0)#求累积总和 张量形状不变
A1=torch.ones(4)
A2=torch.tensor([2,2,2,4])
torch.dot(A1.float(),A2.float())#求点积 就是对应位相乘再相加
A3=torch.ones(3,3)
A4=torch.ones(3)+1
torch.mv(A3,A4)#求向量积，只能是二维和一维的乘，否则报错
torch.mm(A3,A3)#矩阵乘法 只能是二维和二维的乘
#范数 表示一个向量有多大
u=torch.tensor([3,-4])
torch.abs(u).sum()#求L1范数 即绝对值的和
torch.norm(u.float())#求L2范数 即平方和开根号

#微积分
def f(x):
    return 3*x**2-4*x
def numerical_lim(f, x, h):
    return (f(x + h) - f(x)) / h
h=0.1
for i in range(5):
    print(f'h={h:.5f},lim={numerical_lim(f,0.1,h)}')
    h*=0.1
#:.5f表示格式化为5位小数
x = np.arange(0, 3, 0.1)
d2l.plot(x, [f(x), 2 * x - 3], 'x', 'f(x)', legend=['f(x)', 'Tangent line (x=1)'])
d2l.plt.show()


#自动微分
z1=torch.arange(4.0,requires_grad=True)#生成0.0 1.0到3.0
#开启梯度追踪，否z1.grad一直是zone
z2=2*torch.dot(z1,z1)
z2.backward()##求z2梯度并把它储存在z1.grad中，即标量变量的反向转播函数
z1.grad
z1.grad.zero_()#梯度会累积，因此再用之前要清除
#分离计算
x.grad.zero_()
y = x * x
u = y.detach()#u只保留y的值 不保留梯度信息，因此在计算z的梯度时会把u看作常数而不是x的函数
z = u * x

z.sum().backward()
x.grad == u

#概率论
#以掷色子抽样为例子
fair_probs = torch.ones([6]) / 6
multinomial.Multinomial(1, fair_probs).sample()#1表示抽样次数 fair_probs表示每一个元素被抽到的概率，最终被抽到的为1其他为0

#线性神经网络
#预测结果y=x1w1+x2w2+...+XnWn+b 通过给定数据确定系数w和b使得y在预测一个新的数据时尽量准确
#损失函数 度量实际值和预测值之间的差距 是非负的 最常用的是平方误差函数 
# 在训练模型时，需要计算总损失 然后找到一组参数使得总损失最小
#优化模型：梯度下降法 最简单的是计算损失函数的导数
#超参数 可以调整但不在学习过程中更新的参数 比如学习率 批量大小
#参数迭代过程 (w,b)<-(w,b)-(η/β)*平均损失关于参数的导数和 η是学习率 β是批量大小
#





