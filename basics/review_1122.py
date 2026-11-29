# review_1122.py —— 11.22 闭卷回炉：函数 + 文件读写


def check_status(code):
    if 200 <= code <300:            # 空 1：什么状态码算 pass？
        return "pass"
    else:
        return "fail"           # 空 2：其余情况返回什么？


# 把 4 个状态码写进文件，再读回来判断
with open("basics/numbers.txt", "w", encoding="utf-8") as f:   # 空 3：写文件用哪个模式？
    f.write("200\n")
    f.write("201\n")
    f.write("404\n")
    f.write("500\n")

with open("basics/numbers.txt", "r", encoding="utf-8") as f:
    for line in f:
        code = int(line.strip())   # 空 4：读出来是"带换行符的字符串"，怎么变数字？
        print(code, "->", check_status(code))