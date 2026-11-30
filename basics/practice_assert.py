def check_status(code):
    if 200 <= code < 300:
        return "pass"
    return "fail"


CASES = [(200, "pass"), (201, "pass"), (404, "fail"), (500, "fail")]

for code, expected in CASES:
    actual = check_status(code)
    assert actual == expected, f"{code} 期望 {expected}，实际 {actual}"

print("4 条全部通过")