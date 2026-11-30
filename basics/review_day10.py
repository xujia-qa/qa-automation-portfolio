# review_day10.py —— 11.30 补卡点：闭卷重写 check_status + 文件读写

def check_status(code):
    if 200 <= code <300 :
        return "pass"
    return "fail"

with open("basics/day10.txt", "w", encoding="utf-8") as f:
    f.write("200\n201\n404\n500\n")

with open("basics/day10.txt", "r", encoding="utf-8") as f:
    for line in f:
        code = int(line.strip())
        print(code, "->", check_status(code))
