"""
Python + AI 学习轨迹跟踪器（智能滚动版）
- 左侧：列表区域独立滚动
- 右侧：四个 ScrolledText 各自滚动，空白区域滚动整体 Canvas
- 进度自动保存
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
import os

class LearningTrackerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("📘 AI 工程·学习轨迹 | 28天打卡助手")
        self.root.geometry("1200x800")
        
        self.learning_plan = self.create_full_plan()
        self.progress_file = "learning_progress.json"
        self.progress = self.load_progress()
        self.current_day = 1
        
        self.create_ui()
        self.init_display()
    
    # ---------- 学习计划数据 ----------
    def create_full_plan(self):
        plan = []
        # Day 1
        plan.append({
            "day": 1,
            "title": "🚀 第一个程序 & 环境热身",
            "content": """📖 学习内容：
1️⃣ 确认 Python 环境与 Trae 编辑器运行正常
2️⃣ 创建第一个 Python 文件 hello.py，使用 print() 输出
3️⃣ 了解 # 注释，并运行脚本

🔍 运行方式：
- Trae 右上角 ▶️ 运行
- 或终端输入：python hello.py""",
            "code": """# hello.py
print("Hello, Python!")
print("我准备好了！")
# 这是单行注释""",
            "expected_output": """Hello, Python!
我准备好了！""",
            "target": """🎯 今日目标：
✅ 成功运行 hello.py，输出两行文字
✅ 将文件通过 git add/commit/push 同步到 GitHub 仓库"""
        })
        # Day 2
        plan.append({
            "day": 2,
            "title": "📦 变量、整数、浮点数、字符串",
            "content": """📖 学习内容：
- 变量命名规则（字母、数字、下划线，不能数字开头）
- 整数 (int) 类型：age = 20
- 浮点数 (float) 类型：height = 1.75
- 字符串 (str) 类型：name = "张三"
- 使用 print() 输出变量
- 字符串拼接：+ 运算符""",
            "code": """age = 20                # 整数
height = 1.75           # 浮点数
name = "李华"           # 字符串
print("姓名:", name, "年龄:", age, "身高:", height)
next_age = age + 1
print("明年", next_age)

# 字符串拼接
greeting = "你好，" + name
print(greeting)""",
            "expected_output": """姓名：李华 年龄：20 身高：1.75
明年 21
你好，李华""",
            "target": """🎯 今日目标：
✅ 创建 var_demo.py
✅ 定义至少 3 种变量并打印
✅ 完成 git 提交"""
        })
        # Day 3
        plan.append({
            "day": 3,
            "title": "📋 列表 (list) 增删改查",
            "content": """📖 学习内容：
- 列表是可变序列，用 [] 表示
- 索引：从0开始，负数表示倒数
- 切片：[start:end:step]
- 添加元素：append() 尾部添加，insert() 指定位置
- 删除元素：pop() 删除并返回，remove() 删除第一个匹配项
- 修改元素：直接赋值 list[index]=新值
- 查找：index() 返回索引，in 判断是否存在""",
            "code": """shopping = ["苹果", "香蕉"]
shopping.append("橙子")      # 添加
shopping.insert(1, "牛奶")   # 插入
shopping.remove("香蕉")       # 删除
print(shopping[0])           # 索引访问
print(shopping[-1])          # 最后一个元素
print(shopping[1:3])         # 切片

# 修改
shopping[0] = "草莓"
print(shopping)""",
            "expected_output": """苹果
橙子
['牛奶', '橙子']
['草莓', '橙子']""",
            "target": """🎯 今日目标：
✅ 实现一个"购物清单管理器"
✅ 支持添加、删除、显示所有项
✅ 保存到 list_demo.py"""
        })
        # Day 4
        plan.append({
            "day": 4,
            "title": "📚 字典 (dict) 键值对",
            "content": """📖 学习内容：
- 字典存储键值对，用 {} 表示
- 键必须是不可变类型（字符串、数字、元组）
- 添加/修改：dict[key] = value
- 删除：del dict[key] 或 pop(key)
- 安全访问：get(key, default) 避免 KeyError
- 遍历：items() 同时获取键和值""",
            "code": """student = {"name": "小明", "score": 88}
student["age"] = 19          # 新增键值对
student["score"] = 92        # 修改值
del student["age"]           # 删除
print(student.get("name"))   # 安全访问

# 遍历
for key, value in student.items():
    print(f"{key}: {value}")""",
            "expected_output": """小明
name: 小明
score: 92""",
            "target": """🎯 今日目标：
✅ 创建一个学生字典，存储姓名、年龄、成绩
✅ 实现更新成绩功能
✅ 保存到 dict_demo.py"""
        })
        # Day 5
        plan.append({
            "day": 5,
            "title": "⚖️ 条件判断 if/elif/else",
            "content": """📖 学习内容：
- 分支结构：if 条件:
- elif 其他条件:
- else 都不满足:
- 比较运算符：==, !=, >, <, >=, <=
- 逻辑运算符：and, or, not
- 嵌套条件判断""",
            "code": """score = 85
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "D"
print("等级:", grade)

# 逻辑运算符示例
if score >= 60 and score <= 90:
    print("成绩在 60-90 之间")""",
            "expected_output": """等级：B
成绩在 60-90 之间""",
            "target": """🎯 今日目标：
✅ 写一个成绩等级转换器
✅ 输入分数输出 A~E 等级
✅ 处理非法输入（<0 或>100）
✅ 保存到 grade_converter.py"""
        })
        # Day 6
        plan.append({
            "day": 6,
            "title": "🔁 for 循环 & range",
            "content": """📖 学习内容：
- for 遍历序列（字符串、列表、元组等）
- range(stop) / range(start, stop, step) 生成数字序列
- break 跳出整个循环
- continue 跳过本次循环，继续下一次
- else 子句：循环正常结束后执行""",
            "code": """# range 基本用法
for i in range(1, 6):
    print(f"第{i}次循环")

# 遍历列表
fruits = ["苹果", "香蕉", "橘子"]
for fruit in fruits:
    print(fruit)

# 计算 1~100 的和
total = 0
for i in range(1, 101):
    total += i
print("总和:", total)

# 输出偶数
for i in range(2, 101, 2):
    print(i, end=" ")""",
            "expected_output": """第 1 次循环
第 2 次循环
第 3 次循环
第 4 次循环
第 5 次循环
苹果
香蕉
橘子
总和：5050
2 4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42 44 46 48 50 52 54 56 58 60 62 64 66 68 70 72 74 76 78 80 82 84 86 88 90 92 94 96 98 100""",
            "target": """🎯 今日目标：
✅ 计算 1~100 的和
✅ 输出 1~100 内所有偶数
✅ 保存到 for_loop_demo.py"""
        })
        # Day 7
        plan.append({
            "day": 7,
            "title": "🎮 while 循环 + 猜数字游戏",
            "content": """📖 学习内容：
- while 条件: 循环体
- 避免死循环（更新条件变量）
- random 模块：randint(a,b) 生成随机整数
- input() 获取用户输入（返回字符串）
- int() 转换字符串为整数""",
            "code": """import random

secret = random.randint(1, 100)
guess = 0
attempts = 0

print("猜数字游戏开始！(1-100)")

while guess != secret and attempts < 7:
    guess = int(input("猜一个数字："))
    attempts += 1
    
    if guess < secret:
        print("小了！")
    elif guess > secret:
        print("大了！")
    else:
        print(f"恭喜！{attempts}次猜中！")

if attempts >= 7 and guess != secret:
    print(f"游戏结束，答案是{secret}")""",
            "expected_output": """猜数字游戏开始！(1-100)
猜一个数字：50
大了！
猜一个数字：25
小了！
猜一个数字：37
恭喜！3 次猜中！""",
            "target": """🎯 今日目标：
✅ 完成猜数字游戏
✅ 加入次数限制（最多 7 次）
✅ 保存到 guess_number.py"""
        })
        # Day 8
        plan.append({
            "day": 8,
            "title": "🧩 函数定义与调用",
            "content": """📖 学习内容：
- def 函数名(参数): 函数体
- return 返回值（可省略，返回 None）
- 参数传递：位置参数、关键字参数
- 作用域：局部变量、全局变量（global）""",
            "code": """def add(a, b):
    '''计算两个数的和'''
    return a + b

def is_even(n):
    '''判断是否为偶数'''
    return n % 2 == 0

# 调用函数
result = add(3, 5)
print(f"3 + 5 = {result}")

print(f"4 是偶数吗？{is_even(4)}")
print(f"7 是偶数吗？{is_even(7)}")""",
            "expected_output": """3 + 5 = 8
4 是偶数吗？True
7 是偶数吗？False""",
            "target": """🎯 今日目标：
✅ 写一个函数 greet(name, greeting="Hello")
✅ 写一个判断质数的函数
✅ 保存到 function_demo.py"""
        })
        # Day 9
        plan.append({
            "day": 9,
            "title": "🎛️ 默认参数 & 关键字参数",
            "content": """📖 学习内容：
- 默认参数：def func(a, b=10) 调用时可省略 b
- 关键字参数：调用时指定参数名，顺序可变
- 注意：默认参数必须放在位置参数后面
- 默认参数的值在函数定义时计算，不要使用可变对象（如列表）作为默认值""",
            "code": """def introduce(name, age=18, city="北京"):
    '''介绍函数，年龄和城市有默认值'''
    print(f"大家好，我是{name}，今年{age}岁，来自{city}")

# 使用默认参数
introduce("王芳")

# 覆盖默认参数
introduce("李雷", age=20)

# 关键字参数（顺序可变）
introduce(city="上海", name="韩梅梅")""",
            "expected_output": """大家好，我是王芳，今年 18 岁，来自北京
大家好，我是李雷，今年 20 岁，来自北京
大家好，我是韩梅梅，今年 18 岁，来自上海""",
            "target": """🎯 今日目标：
✅ 写一个创建个人档案函数
✅ 包含必填姓名、可选年龄/城市
✅ 保存到 profile_demo.py"""
        })
        # Day 10
        plan.append({
            "day": 10,
            "title": "🌟 *args 与 **kwargs",
            "content": """📖 学习内容：
- *args 接收任意多个位置参数（元组）
- **kwargs 接收任意多个关键字参数（字典）
- 可以混合使用：def func(a, b, *args, **kwargs)
- 常用于装饰器、函数包装等场景""",
            "code": """def sum_all(*nums):
    '''计算任意多个数字的和'''
    return sum(nums)

def show_info(**info):
    '''显示任意多个关键字参数'''
    for key, value in info.items():
        print(f"{key}: {value}")

# 使用*args
print(sum_all(1, 2, 3, 4, 5))

# 使用**kwargs
show_info(name="小明", age=18, city="北京")""",
            "expected_output": """15
name: 小明
age: 18
city: 北京""",
            "target": """🎯 今日目标：
✅ 实现一个函数，接收任意多个学生分数
✅ 返回平均分、最高分、最低分
✅ 保存到 flexible_args.py"""
        })
        # Day 11
        plan.append({
            "day": 11,
            "title": "📂 文件读取 (open/read)",
            "content": """📖 学习内容：
- open(file, mode, encoding) 打开文件
- mode: 'r' 读取, 'w' 写入, 'a' 追加, 'b' 二进制
- read() 读取全部内容
- readline() 读取一行
- readlines() 读取所有行到列表
- with 语句自动关闭文件，推荐使用""",
            "code": """# 方式 1：读取全部内容
with open("data.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

# 方式 2：逐行读取
with open("data.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

# 方式 3：读取所有行到列表
with open("data.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    print(f"共{len(lines)}行")""",
            "expected_output": """（假设 data.txt 内容为：）
第一行
第二行
第三行

第一行
第二行
第三行
共 3 行""",
            "target": """🎯 今日目标：
✅ 读取一个本地的文本文件
✅ 统计行数并打印
✅ 保存到 file_read.py"""
        })
        # Day 12
        plan.append({
            "day": 12,
            "title": "✍️ 文件写入与追加",
            "content": """📖 学习内容：
- 'w' 模式：写入，文件不存在则创建，存在则覆盖
- 'a' 模式：追加，写入到文件末尾
- write() 写入字符串
- writelines() 写入字符串列表（不会自动换行）
- 注意：写入后要 close() 或使用 with 自动关闭""",
            "code": """# 写入模式（会覆盖原内容）
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("第一条日志\\n")
    f.write("第二条日志\\n")

# 追加模式（在末尾添加）
with open("log.txt", "a", encoding="utf-8") as f:
    f.write("新记录\\n")
    f.write("又一条记录\\n")""",
            "expected_output": """（文件 log.txt 被创建并写入内容）""",
            "target": """🎯 今日目标：
✅ 实现一个简单的日记本
✅ 能写入新内容并保存
✅ 保存到 diary.py"""
        })
        # Day 13
        plan.append({
            "day": 13,
            "title": "⚠️ 异常处理 try/except",
            "content": """📖 学习内容：
- try: 可能出错的代码
- except 异常类型: 处理错误
- else: 没有异常时执行
- finally: 无论是否异常都会执行
- 常见异常：ValueError, ZeroDivisionError, FileNotFoundError, TypeError""",
            "code": """# 基本异常处理
try:
    num = int(input("输入数字："))
    result = 10 / num
    print(f"结果：{result}")
except ValueError:
    print("❌ 请输入合法数字！")
except ZeroDivisionError:
    print("❌ 除数不能为零！")
finally:
    print("程序结束")

# 处理多个异常
try:
    with open("test.txt", "r") as f:
        content = f.read()
except (FileNotFoundError, PermissionError) as e:
    print(f"文件操作失败：{e}")""",
            "expected_output": """（假设输入 5）
结果：2.0
程序结束""",
            "target": """🎯 今日目标：
✅ 完善猜数字游戏
✅ 对非数字输入进行友好提示
✅ 保存到 guess_number_v2.py"""
        })
        # Day 14
        plan.append({
            "day": 14,
            "title": "🗃️ JSON 序列化与反序列化",
            "content": """📖 学习内容：
- json 模块：dump, load, dumps, loads
- dump(obj, file) 将 Python 对象写入文件
- load(file) 从文件读取 JSON 数据
- dumps(obj) 转为 JSON 字符串
- loads(str) 从 JSON 字符串解析
- ensure_ascii=False 支持中文
- indent 参数美化输出""",
            "code": """import json

# 保存数据到 JSON 文件
data = {
    "name": "陈晨",
    "age": 18,
    "scores": [88, 92, 85]
}

with open("student.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    print("保存成功！")

# 从 JSON 文件读取数据
with open("student.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)
    print(f"姓名：{loaded_data['name']}")
    print(f"年龄：{loaded_data['age']}")""",
            "expected_output": """保存成功！
姓名：陈晨
年龄：18""",
            "target": """🎯 今日目标：
✅ 将"通讯录"字典保存为 contacts.json
✅ 实现读取功能
✅ 保存到 json_demo.py"""
        })
        # Day 15
        plan.append({
            "day": 15,
            "title": "🏛️ 类与对象 (class)",
            "content": """📖 学习内容：
- class 类名: 定义类
- __init__(self) 构造方法，初始化实例属性
- self 指向实例本身
- 方法：定义在类中的函数，第一个参数为 self
- 创建对象：对象名 = 类名(参数)
- 访问属性/方法：对象.属性，对象.方法()""",
            "code": """class Dog:
    '''小狗类'''
    
    def __init__(self, name, age):
        '''初始化方法'''
        self.name = name
        self.age = age
    
    def bark(self):
        '''小狗叫'''
        return f"{self.name}在汪汪叫"
    
    def info(self):
        '''显示信息'''
        return f"{self.name}, {self.age}岁"

# 创建对象
my_dog = Dog("小白", 3)
print(my_dog.info())
print(my_dog.bark())""",
            "expected_output": """小白，3 岁
小白在汪汪叫""",
            "target": """🎯 今日目标：
✅ 创建 Student 类
✅ 包含姓名、学号属性
✅ 添加 show_info() 方法
✅ 保存到 class_demo.py"""
        })
        # Day 16
        plan.append({
            "day": 16,
            "title": "🔧 构造函数与 self",
            "content": """📖 学习内容：
- __init__ 方法在创建对象时自动调用
- self 代表当前对象，必须作为第一个参数
- 实例属性：self.属性名，每个对象独立
- 类属性：直接定义在类中，所有对象共享
- 修改类属性通过 类名.属性 或 对象.__class__.属性""",
            "code": """class Car:
    '''汽车类'''
    
    # 类属性（所有实例共享）
    wheels = 4
    
    def __init__(self, brand, price):
        '''构造方法'''
        self.brand = brand  # 实例属性
        self.price = price
    
    def discount(self, percent):
        '''打折'''
        return self.price * percent

# 创建多个实例
car1 = Car("宝马", 500000)
car2 = Car("奔驰", 600000)

print(f"{car1.brand} 价格：{car1.price}")
print(f"{car2.brand} 价格：{car2.price}")
print(f"打 8 折后：{car1.discount(0.8)}")""",
            "expected_output": """宝马 价格：500000
奔驰 价格：600000
打 8 折后：400000.0""",
            "target": """🎯 今日目标：
✅ 为 Car 类添加 discount() 方法
✅ 返回打折后价格
✅ 创建至少 3 个实例
✅ 保存到 car_class.py"""
        })
        # Day 17
        plan.append({
            "day": 17,
            "title": "🧬 实例方法/类方法/静态方法",
            "content": """📖 学习内容：
- 实例方法：第一个参数 self，只能通过实例调用
- 类方法：@classmethod，第一个参数 cls，可通过类或实例调用
- 静态方法：@staticmethod，无特殊参数，相当于普通函数但放在类中
- 使用场景：类方法用于工厂模式，静态方法用于工具函数""",
            "code": """class Math:
    '''数学工具类'''
    
    # 实例方法
    def add(self, a, b):
        return a + b
    
    # 类方法
    @classmethod
    def get_info(cls):
        return f"这是{cls.__name__}类"
    
    # 静态方法
    @staticmethod
    def multiply(a, b):
        return a * b

# 调用不同方法
m = Math()
print(m.add(3, 5))              # 实例方法
print(Math.get_info())          # 类方法
print(Math.multiply(4, 5))      # 静态方法""",
            "expected_output": """8
这是 Math 类
20""",
            "target": """🎯 今日目标：
✅ 写一个工具类
✅ 包含静态方法计算圆面积
✅ 包含类方法返回类信息
✅ 保存到 math_utils.py"""
        })
        # Day 18
        plan.append({
            "day": 18,
            "title": "🔒 property 属性封装",
            "content": """📖 学习内容：
- @property 装饰器：将方法转为属性调用，实现 getter
- @属性名.setter：设置属性值，实现 setter
- 优点：可以在设置属性时进行验证、日志等操作
- 封装内部实现，提供统一接口""",
            "code": """class Person:
    '''人类'''
    
    def __init__(self, name, age):
        self.name = name
        self._age = age  # 受保护的属性
    
    @property
    def age(self):
        '''getter：获取年龄'''
        return self._age
    
    @age.setter
    def age(self, value):
        '''setter：设置年龄（带验证）'''
        if value > 0 and value < 150:
            self._age = value
        else:
            print(\"❌ 年龄必须在 0-150 之间\")

p = Person(\"小明\", 18)\nprint(f\"年龄：{p.age}\")  # 自动调用 getter\np.age = 20              # 自动调用 setter\nprint(f\"新年龄：{p.age}\")\np.age = 200             # 触发验证""",
            "expected_output": """年龄：18
新年龄：20
❌ 年龄必须在 0-150 之间""",
            "target": """🎯 今日目标：
✅ 为 Student 类添加成绩属性
✅ 设置范围 0~100
✅ 保存到 property_demo.py"""
        })
        # Day 19
        plan.append({
            "day": 19,
            "title": "🌿 继承 (inheritance)",
            "content": """📖 学习内容：
- 子类继承父类：class Child(Parent):
- super() 调用父类方法
- 方法重写：子类定义同名方法覆盖父类
- 多继承：class Child(Parent1, Parent2): 按顺序搜索
- isinstance(obj, Class) 判断类型""",
            "code": """class Animal:
    '''动物基类'''
    
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return "..."

class Dog(Animal):
    '''狗类（继承自动物）'''
    
    def speak(self):  # 重写父类方法
        return f"{self.name}汪汪汪"

class Cat(Animal):
    '''猫类'''
    
    def speak(self):
        return f"{self.name}喵喵喵"

# 使用继承
dog = Dog("旺财")
cat = Cat("咪咪")
print(dog.speak())
print(cat.speak())""",
            "expected_output": """旺财汪汪汪
咪咪喵喵喵""",
            "target": """🎯 今日目标：
✅ 定义 Person 父类
✅ Student 子类增加年级属性
✅ 保存到 inheritance_demo.py"""
        })
        # Day 20
        plan.append({
            "day": 20,
            "title": "🧩 组合 (Composition)",
            "content": """📖 学习内容：
- "有一个"关系（has-a） vs "是一个"关系（is-a）
- 一个类包含另一个类的实例作为属性
- 组合比继承更灵活，降低耦合
- 常用于构建复杂对象""",
            "code": """class Engine:
    '''发动机类'''
    
    def __init__(self, power):
        self.power = power
    
    def start(self):
        return f"{self.power}马力的发动机启动了"

class Car:
    '''汽车类（使用组合）'''
    
    def __init__(self, brand, engine_power):
        self.brand = brand
        self.engine = Engine(engine_power)  # 组合：汽车有一个发动机
    
    def start(self):
        return f"{self.brand}汽车：{self.engine.start()}"

# 使用组合
my_car = Car("特斯拉", 500)
print(my_car.start())""",
            "expected_output": """特斯拉汽车：500 马力的发动机启动了""",
            "target": """🎯 今日目标：
✅ 构建 Library 和 Book 组合关系
✅ 实现馆藏管理
✅ 保存到 library_system.py"""
        })
        # Day 21
        plan.append({
            "day": 21,
            "title": "📒 综合练习：OOP 笔记本",
            "content": """📖 学习内容：
- 综合运用类、对象、列表、文件操作
- Note 类：单条笔记
- Notebook 类：笔记集合，支持增删改查
- JSON 持久化存储
- 命令行交互界面""",
            "code": """import json

class Note:
    '''笔记类'''
    
    def __init__(self, title, content):
        self.title = title
        self.content = content
    
    def to_dict(self):
        return {"title": self.title, "content": self.content}

class Notebook:
    '''笔记本类'''
    
    def __init__(self, name):
        self.name = name
        self.notes = []
    
    def add_note(self, title, content):
        note = Note(title, content)
        self.notes.append(note)
        print(f"✅ 添加笔记：{title}")
    
    def show_all(self):
        for i, note in enumerate(self.notes, 1):
            print(f"{i}. {note.title}")
    
    def save(self, filename):
        data = [n.to_dict() for n in self.notes]
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print("保存成功")

# 使用
nb = Notebook("学习笔记")
nb.add_note("Python", "Python 很有趣")
nb.add_note("AI", "AI 很强大")
nb.show_all()""",
            "expected_output": """✅ 添加笔记：Python
✅ 添加笔记：AI
1. Python
2. AI""",
            "target": """🎯 今日目标：
✅ 实现命令行笔记本
✅ 支持增删改查功能
✅ 可将笔记保存到文件
✅ 保存到 notebook_app.py"""
        })
        # Day 22
        plan.append({
            "day": 22,
            "title": "🎲 random 模块进阶",
            "content": """📖 学习内容：
- random.choice(seq) 随机选择一个元素
- random.sample(population, k) 随机抽样不重复
- random.shuffle(x) 随机打乱顺序（原地修改）
- random.randint(a,b) 随机整数
- random.random() 随机浮点数 [0.0,1.0)""",
            "code": """import random

# 随机选择
fruits = ["苹果", "香蕉", "橘子", "葡萄"]
print(f"随机选择：{random.choice(fruits)}")

# 随机打乱
random.shuffle(fruits)
print(f"打乱后：{fruits}")

# 随机抽样（不重复）
winners = random.sample(fruits, 2)
print(f"获奖者：{winners}")

# 生成随机数
print(f"随机整数：{random.randint(1, 100)}")
print(f"随机小数：{random.random()}")""",
            "expected_output": """随机选择：橘子
打乱后：['葡萄', '苹果', '香蕉', '橘子']
获奖者：['葡萄', '香蕉']
随机整数：42
随机小数：0.123456789""",
            "target": """🎯 今日目标：
✅ 实现一个随机抽奖程序
✅ 从名单中抽取三等奖 3 人
✅ 保存到 lottery.py"""
        })
        # Day 23
        plan.append({
            "day": 23,
            "title": "⏰ datetime 日期时间",
            "content": """📖 学习内容：
- datetime 模块：date, time, datetime, timedelta
- datetime.now() 获取当前日期时间
- strftime(format) 格式化输出
- strptime(string, format) 字符串解析为 datetime
- timedelta 日期加减运算""",
            "code": """from datetime import datetime, timedelta

# 获取当前时间
now = datetime.now()
print(f"现在：{now}")

# 格式化输出
print(f"日期：{now.strftime('%Y-%m-%d')}")
print(f"时间：{now.strftime('%H:%M:%S')}")

# 日期运算
tomorrow = now + timedelta(days=1)
print(f"明天：{tomorrow.strftime('%Y-%m-%d')}")

# 计算日期差
d1 = datetime(2024, 12, 31)
d2 = datetime(2025, 1, 1)
diff = d2 - d1
print(f"相差{diff.days}天")""",
            "expected_output": """现在：2026-04-05 14:30:00
日期：2026-04-05
时间：14:30:00
明天：2026-04-06
相差 1 天""",
            "target": """🎯 今日目标：
✅ 显示距离期末考试倒计时天数
✅ 保存到 countdown.py"""
        })
        # Day 24
        plan.append({
            "day": 24,
            "title": "📁 os 模块与文件系统",
            "content": """📖 学习内容：
- os.getcwd() 获取当前工作目录
- os.listdir(path) 列出目录内容
- os.path 子模块：exists, isfile, isdir, join, getsize
- os.mkdir() 创建目录
- os.remove() 删除文件
- shutil 模块用于高级文件操作""",
            "code": """import os

# 列出当前目录所有文件
files = os.listdir('.')
print("当前目录文件：")
for f in files:
    print(f"  {f}")

# 筛选.py 文件
py_files = [f for f in files if f.endswith('.py')]
print(f"\\nPython 文件：{py_files}")

# 获取文件信息
for f in py_files:
    size = os.path.getsize(f)
    print(f"{f}: {size}字节")

# 创建目录
os.makedirs('test_dir', exist_ok=True)
print("\\n创建目录成功")""",
            "expected_output": """当前目录文件：
  learning_tracker.py
  hello.py
  ...

Python 文件：['learning_tracker.py', 'hello.py']
learning_tracker.py: 45678 字节
hello.py: 56 字节

创建目录成功""",
            "target": """🎯 今日目标：
✅ 编写脚本统计当前目录下所有 Python 文件总行数
✅ 保存到 file_counter.py"""
        })
        # Day 25
        plan.append({
            "day": 25,
            "title": "🔍 re 正则表达式入门",
            "content": """📖 学习内容：
- re.match() 从字符串开头匹配
- re.search() 搜索第一个匹配
- re.findall() 返回所有匹配的列表
- 常用元字符：. ^ $ * + ? { } [ ] \\ | ( )
- 常用简写：\\d 数字，\\w 单词字符，\\s 空白符""",
            "code": """import re

text = "我的电话是 123-4567，邮箱是 test@example.com"

# 搜索匹配
phone = re.search(r'\\d{3}-\\d{4}', text)
if phone:
    print(f"电话：{phone.group()}")

# 查找所有邮箱
emails = re.findall(r'[\\w.-]+@[\\w.-]+', text)
print(f"邮箱：{emails}")

# 提取数字
numbers = re.findall(r'\\d+', text)
print(f"数字：{numbers}")""",
            "expected_output": """电话：123-4567
邮箱：['test@example.com']
数字：['123', '4567']""",
            "target": """🎯 今日目标：
✅ 从一段文本中提取所有邮箱地址
✅ 保存到 regex_demo.py"""
        })
        # Day 26
        plan.append({
            "day": 26,
            "title": "✨ 列表推导式 & 生成式",
            "content": """📖 学习内容：
- 列表推导式：[表达式 for 变量 in 可迭代对象 if 条件]
- 集合推导式：{表达式 for 变量 in ...}
- 字典推导式：{键表达式: 值表达式 for 变量 in ...}
- 生成器表达式：(表达式 for 变量 in ...) 返回生成器，节省内存""",
            "code": """# 传统方式
squares = []
for i in range(10):
    squares.append(i ** 2)

# 列表推导式（一行搞定）
squares = [i ** 2 for i in range(10)]
print(f"平方：{squares}")

# 带条件过滤
even_squares = [i ** 2 for i in range(10) if i % 2 == 0]
print(f"偶数平方：{even_squares}")

# 字典推导式
square_dict = {i: i**2 for i in range(5)}
print(f"字典：{square_dict}")

# 生成器表达式
gen = (i**2 for i in range(10))
print(f"生成器：{gen}")
print(next(gen))""",
            "expected_output": """平方：[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
偶数平方：[0, 4, 16, 36, 64]
字典：{0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
生成器：<generator object <genexpr> at 0x...>
0""",
            "target": """🎯 今日目标：
✅ 用列表推导式生成 1~50 内所有 3 的倍数
✅ 保存到 comprehension_demo.py"""
        })
        # Day 27
        plan.append({
            "day": 27,
            "title": "📝 综合复习与自测",
            "content": """📖 学习内容：
- 回顾前26天所有知识点
- 变量、数据类型、流程控制
- 函数、模块、文件操作
- 异常处理、JSON、正则
- 面向对象编程（类、继承、封装、多态）
- 完成一个综合小项目：购物车系统""",
            "code": """# 综合示例：购物车系统
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class ShoppingCart:
    def __init__(self):
        self.items = []
    
    def add_item(self, product, quantity=1):
        self.items.append({
            "product": product,
            "quantity": quantity
        })
    
    def total(self):
        return sum(
            item["product"].price * item["quantity"] 
            for item in self.items
        )
    
    def show(self):
        for item in self.items:
            p = item["product"]
            q = item["quantity"]
            print(f"{p.name} x{q} = {p.price*q}元")

# 使用
p1 = Product("苹果", 5)
p2 = Product("香蕉", 3)
cart = ShoppingCart()
cart.add_item(p1, 2)
cart.add_item(p2, 3)
cart.show()
print(f"总计：{cart.total()}元")""",
            "expected_output": """苹果 x2 = 10 元
香蕉 x3 = 9 元
总计：19 元""",
            "target": """🎯 今日目标：
✅ 独立完成一个小型购物车系统
✅ 包含商品类和购物车类
✅ 保存到 shopping_cart.py"""
        })
        # Day 28
        plan.append({
            "day": 28,
            "title": "🎓 最终项目：学生成绩管理系统",
            "content": """📖 学习内容：
- 综合运用所有知识
- 类设计（Student, StudentManager）
- 文件持久化（JSON）
- 异常处理
- 命令行菜单交互
- 增删改查功能""",
            "code": """import json

class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score
    
    def to_dict(self):
        return {"name": self.name, "score": self.score}

class StudentManager:
    def __init__(self):
        self.students = []
    
    def add_student(self, name, score):
        if score < 0 or score > 100:
            print("❌ 成绩必须在 0-100 之间")
            return
        student = Student(name, score)
        self.students.append(student)
        print(f"✅ 添加学生：{name}")
    
    def average_score(self):
        if not self.students:
            return 0
        total = sum(s.score for s in self.students)
        return total / len(self.students)
    
    def save_to_file(self, filename):
        data = [s.to_dict() for s in self.students]
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print("✅ 保存成功")
    
    def load_from_file(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            self.students = [Student(d['name'], d['score']) for d in data]
            print("✅ 加载成功")
        except FileNotFoundError:
            print("文件不存在")

# 使用
manager = StudentManager()
manager.add_student("小明", 88)
manager.add_student("小红", 92)
print(f"平均分：{manager.average_score():.2f}")
manager.save_to_file("students.json")""",
            "expected_output": """✅ 添加学生：小明
✅ 添加学生：小红
平均分：90.00
✅ 保存成功""",
            "target": """🎯 今日目标：
✅ 完成成绩管理系统的全部功能
✅ 增删改查学生
✅ 计算平均分
✅ 保存到 JSON 文件
✅ 上传 GitHub 作为里程碑
✅ 保存到 grade_manager.py"""
        })
        return plan
    
    # ---------- 进度存取 ----------
    def load_progress(self):
        if os.path.exists(self.progress_file):
            try:
                with open(self.progress_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_progress(self):
        with open(self.progress_file, 'w', encoding='utf-8') as f:
            json.dump(self.progress, f, ensure_ascii=False, indent=2)
    
    # ---------- UI 构建 ----------
    def create_ui(self):
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        left_panel = ttk.Frame(main_frame, width=350)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 5))
        left_panel.pack_propagate(False)
        
        right_panel = ttk.Frame(main_frame)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.create_left_panel(left_panel)
        self.create_right_panel(right_panel)
    
    def create_left_panel(self, parent):
        title_frame = ttk.Frame(parent)
        title_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Label(title_frame, text="📘 AI 工程·学习轨迹", font=("Microsoft YaHei UI", 16, "bold")).pack()
        ttk.Label(title_frame, text="28 天 Python+AI 打卡计划", font=("Microsoft YaHei UI", 9), foreground="#666").pack(pady=(0,10))
        
        progress_frame = ttk.LabelFrame(parent, text="📊 学习进度", padding=10)
        progress_frame.pack(fill=tk.X, pady=(0, 10))
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, maximum=100, mode='determinate')
        self.progress_bar.pack(fill=tk.X)
        self.progress_label = ttk.Label(progress_frame, text="完成天数：0 / 28", font=("Microsoft YaHei UI", 10))
        self.progress_label.pack(pady=(5,0))
        
        list_frame = ttk.LabelFrame(parent, text="📅 学习计划", padding=5)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        self.canvas = tk.Canvas(list_frame, bg="#f5f5f5", highlightthickness=0)
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.days_container = ttk.Frame(self.canvas)
        self.canvas_window = self.canvas.create_window((0, 0), window=self.days_container, anchor="nw")
        
        self.days_container.bind("<Configure>", self._on_left_container_configure)
        self.canvas.bind("<Configure>", self._on_left_canvas_configure)
        self._bind_left_wheel()
        
        btn_frame = ttk.Frame(parent)
        btn_frame.pack(fill=tk.X, pady=(10,0))
        ttk.Button(btn_frame, text="🔄 重置进度", command=self.reset_progress).pack(side=tk.LEFT, padx=(0,5))
        ttk.Button(btn_frame, text="🔄 刷新", command=self.refresh_display).pack(side=tk.LEFT)
    
    def _on_left_container_configure(self, event):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def _on_left_canvas_configure(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)
    
    def _bind_left_wheel(self):
        def on_left_wheel(event):
            if event.num == 4 or (hasattr(event, 'delta') and event.delta > 0):
                self.canvas.yview_scroll(-1, "units")
            elif event.num == 5 or (hasattr(event, 'delta') and event.delta < 0):
                self.canvas.yview_scroll(1, "units")
        self.canvas.bind("<MouseWheel>", on_left_wheel)
        self.canvas.bind("<Button-4>", on_left_wheel)
        self.canvas.bind("<Button-5>", on_left_wheel)
    
    def create_right_panel(self, parent):
        header = ttk.Frame(parent)
        header.pack(fill=tk.X, pady=10, padx=15)
        self.day_title = ttk.Label(header, text="Day 1", font=("Microsoft YaHei UI", 18, "bold"))
        self.day_title.pack(side=tk.LEFT)
        self.complete_btn = ttk.Button(header, text="✅ 标记今日完成", command=self.toggle_complete)
        self.complete_btn.pack(side=tk.RIGHT)
        
        main_frame = ttk.Frame(parent)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        self.right_canvas = tk.Canvas(main_frame, bg="#ffffff", highlightthickness=0)
        right_scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=self.right_canvas.yview)
        self.right_canvas.configure(yscrollcommand=right_scrollbar.set)
        right_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.right_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.right_content = ttk.Frame(self.right_canvas)
        self.right_canvas_window = self.right_canvas.create_window((0, 0), window=self.right_content, anchor="nw")
        
        self.right_content.bind("<Configure>", self._on_right_content_configure)
        self.right_canvas.bind("<Configure>", self._on_right_canvas_configure)
        self._bind_canvas_wheel()  # 右侧整体滚动
        
        self.right_content.columnconfigure(0, weight=1)
        
        # 四个区块，使用辅助方法创建
        content_frame = ttk.LabelFrame(self.right_content, text="📖 学习内容", padding=8)
        content_frame.grid(row=0, column=0, sticky="ew", padx=15, pady=5)
        content_frame.columnconfigure(0, weight=1)
        self.content_text = self._create_scrolled_text(content_frame, height=6)
        self.content_text.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        
        output_frame = ttk.LabelFrame(self.right_content, text="▶️ 运行效果", padding=8)
        output_frame.grid(row=1, column=0, sticky="ew", padx=15, pady=5)
        output_frame.columnconfigure(0, weight=1)
        self.output_text = self._create_scrolled_text(output_frame, height=4, font=("Consolas", 9), bg="#f0f0f0")
        self.output_text.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        
        code_frame = ttk.LabelFrame(self.right_content, text="💻 代码示例", padding=8)
        code_frame.grid(row=2, column=0, sticky="ew", padx=15, pady=5)
        code_frame.columnconfigure(0, weight=1)
        self.code_text = self._create_scrolled_text(code_frame, height=8, font=("Consolas", 9), bg="#1e1e1e", fg="#d4d4d4")
        self.code_text.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        
        target_frame = ttk.LabelFrame(self.right_content, text="🎯 今日目标", padding=8)
        target_frame.grid(row=3, column=0, sticky="ew", padx=15, pady=5)
        target_frame.columnconfigure(0, weight=1)
        self.target_text = self._create_scrolled_text(target_frame, height=5, bg="#e8f5e9", fg="#1b5e20")
        self.target_text.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        
        ttk.Label(self.right_content, text="").grid(row=4, column=0, pady=10)
    
    def _create_scrolled_text(self, parent, height=6, font=("Microsoft YaHei UI", 10), bg="#fafafa", fg="#333", wrap=tk.WORD):
        st = scrolledtext.ScrolledText(parent, wrap=wrap, font=font, bg=bg, fg=fg, padx=10, pady=10, spacing1=3, spacing3=3, height=height)
        
        def on_text_wheel(event):
            if event.num == 4 or (hasattr(event, 'delta') and event.delta > 0):
                st.yview_scroll(-1, "units")
            elif event.num == 5 or (hasattr(event, 'delta') and event.delta < 0):
                st.yview_scroll(1, "units")
            return "break"
        
        st.bind("<MouseWheel>", on_text_wheel)
        st.bind("<Button-4>", on_text_wheel)
        st.bind("<Button-5>", on_text_wheel)
        return st
    
    def _bind_canvas_wheel(self):
        def on_canvas_wheel(event):
            if event.num == 4 or (hasattr(event, 'delta') and event.delta > 0):
                self.right_canvas.yview_scroll(-1, "units")
            elif event.num == 5 or (hasattr(event, 'delta') and event.delta < 0):
                self.right_canvas.yview_scroll(1, "units")
        self.right_canvas.bind("<MouseWheel>", on_canvas_wheel)
        self.right_canvas.bind("<Button-4>", on_canvas_wheel)
        self.right_canvas.bind("<Button-5>", on_canvas_wheel)
    
    def _on_right_content_configure(self, event):
        self.right_canvas.configure(scrollregion=self.right_canvas.bbox("all"))
    
    def _on_right_canvas_configure(self, event):
        self.right_canvas.itemconfig(self.right_canvas_window, width=event.width)
    
    # ---------- 数据展示与交互 ----------
    def init_display(self):
        self.render_days_list()
        self.load_day_content(1)
        self.update_progress_display()
    
    def render_days_list(self):
        for widget in self.days_container.winfo_children():
            widget.destroy()
        style = ttk.Style()
        style.configure("Highlight.TFrame", background="#e0e7ff")
        for plan in self.learning_plan:
            day = plan["day"]
            day_key = f"day_{day}"
            completed = self.progress.get(day_key, {}).get("completed", False)
            row = ttk.Frame(self.days_container)
            row.pack(fill=tk.X, pady=2, padx=5)
            var = tk.BooleanVar(value=completed)
            cb = ttk.Checkbutton(row, variable=var, command=lambda d=day, v=var: self.toggle_day_complete(d, v))
            cb.pack(side=tk.LEFT, padx=(0,5))
            day_lbl = ttk.Label(row, text=f"Day {day}", font=("Microsoft YaHei UI", 9, "bold"), cursor="hand2", foreground="#1976d2")
            day_lbl.pack(side=tk.LEFT, padx=(0,5))
            day_lbl.bind("<Button-1>", lambda e, d=day: self.load_day_content(d))
            title_lbl = ttk.Label(row, text=plan['title'], font=("Microsoft YaHei UI", 9), cursor="hand2", wraplength=220)
            title_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)
            title_lbl.bind("<Button-1>", lambda e, d=day: self.load_day_content(d))
            if day == self.current_day:
                row.configure(style="Highlight.TFrame")
        self.days_container.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def load_day_content(self, day):
        self.current_day = day
        plan = next((p for p in self.learning_plan if p["day"] == day), None)
        if not plan:
            return
        self.day_title.config(text=f"Day {day}: {plan['title']}")
        self.content_text.delete(1.0, tk.END)
        self.content_text.insert(tk.END, plan["content"])
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, plan.get("expected_output", "# 运行代码后的预期输出结果将显示在这里"))
        self.code_text.delete(1.0, tk.END)
        self.code_text.insert(tk.END, plan["code"])
        self.target_text.delete(1.0, tk.END)
        self.target_text.insert(tk.END, plan["target"])
        completed = self.progress.get(f"day_{day}", {}).get("completed", False)
        self.complete_btn.config(text="✅ 已完成" if completed else "✅ 标记今日完成")
        self.render_days_list()
    
    def toggle_complete(self):
        day_key = f"day_{self.current_day}"
        if day_key in self.progress:
            self.progress[day_key]["completed"] = not self.progress[day_key]["completed"]
        else:
            self.progress[day_key] = {"completed": True}
        self.save_progress()
        self.update_progress_display()
        self.load_day_content(self.current_day)
    
    def toggle_day_complete(self, day, check_var):
        day_key = f"day_{day}"
        if check_var.get():
            self.progress[day_key] = {"completed": True}
        else:
            if day_key in self.progress:
                self.progress[day_key]["completed"] = False
        self.save_progress()
        self.update_progress_display()
        if day == self.current_day:
            self.load_day_content(day)
        else:
            self.render_days_list()
    
    def update_progress_display(self):
        total = len(self.learning_plan)
        completed = sum(1 for k in self.progress if self.progress.get(k, {}).get("completed", False))
        percent = (completed / total) * 100 if total else 0
        self.progress_var.set(percent)
        self.progress_label.config(text=f"完成天数：{completed} / {total}")
    
    def reset_progress(self):
        if messagebox.askyesno("确认", "确定重置所有进度吗？"):
            self.progress = {}
            self.save_progress()
            self.update_progress_display()
            self.render_days_list()
            self.load_day_content(1)
    
    def refresh_display(self):
        self.progress = self.load_progress()
        self.update_progress_display()
        self.render_days_list()
        self.load_day_content(self.current_day)


if __name__ == "__main__":
    root = tk.Tk()
    app = LearningTrackerGUI(root)
    root.mainloop()