# 元素无序，不可重复，可修改
# 定义
s1 = {1 ,2, 3, 4, 5}
s2 = {4, 5, 6, 7, 8}
# 定义空集合    --不能用s = {}
s0 = set()


# 常用函数
# add()             添加元素到集合中
# remove()          移除集合中的指定元素
# pop()             随即删除集合中的元素并返回
# clear()           清空集合
# difference()      求两个集合的差集
# union()           求并集
# intersection()    求交集

print(s1.pop())
print(s1)
print(s1.difference(s2))
print(s1.union(s2))
print(s1.intersection(s2))


# 交集 &        并集 |          差集 -

# eg1
#选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}
# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁", "王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}
#选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子", "红蝶", "厉飞雨", "韩立", "曾牛"}
#选修艺术学生名单
art_set = {"遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}

# 同时选修法语和艺术的学生
a = french_set.intersection(art_set)
print(a)
# 方法二：
# a = french_set & art_set

# 同时选修四门课的学生
b = french_set.intersection(basketball_set, football_set, art_set)
print(b)

# 修足球但是没修篮球的学生
c1 = football_set.difference(basketball_set)
print(c1)
# 方式二：
# c =football_set - basketball_set
# 方式三：                                      -------集合推导式
c2 = {s for s in football_set if s not in basketball_set}
print(c2)

# 统计每个学生选修课程的数量
# 学生名单
stu = football_set | basketball_set | french_set | art_set

list = [*football_set, *basketball_set, *french_set, *art_set]      #解包

for s in stu:
    print(f"{s}选修了{list.count(s)}门课程")