# os / json / datetime / math / random / re 等等都是python内置模块
# 导入模块
# import 模块名              -->调用；模块名.功能名()
# import 模块名 as 别名      --> 调用：别名.功能名()
# from 模块名 import 功能名1，功能名2    --> 调用：功能名()
# from 模块名 import 功能名 as 别名     -->调用：别名()
# from 模块名 import *       --> 调用：功能名()

import random as rd
for i in range(5):
    print(rd.randint(1, 100))



import area
print(area.Area(10))



from model1 import *
m1()
print(AAA)







# 包：本质是文件夹，里面包含多个模块
# 包里面都有__init__.py文件，用来描述当前包的信息
# 包的导入                          调用
# import 包名.模块名                包名.模块名.功能名()
# from 包名 import 模块名           模块名.功能名()
# from 包名 import *                模块名.功能名()
# from 包名.模块名 import 功能名     功能名()
# from 包名.模块名 import *         功能名()



from box import *
lll = model0.List(["a", "b"], ["c", "d"])
print(lll)
print(model.Sum(lll))


# 若要使用 " from 包名 import * " 来导入模块
# 要在__init__.py文件中定义__all__ = [模块1，模块2]