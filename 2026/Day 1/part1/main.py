import statistics

with open("input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    nums = []
    for line in lines:
        nums.append(int(line))
    common = []
    for i in range(3):
        mode = statistics.mode(nums)
        common.append(mode)
        while nums.count(mode) != 0:
            nums.remove(mode)

    result = common[0] * common[1] * common[2]

    print(result)