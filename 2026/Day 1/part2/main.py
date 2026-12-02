import statistics

with open("input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    nums = []
    for line in lines:
        nums.append(int(line))
    common = []

    unique = set(nums)

    for i in range(len(unique)-3):
        mode = statistics.mode(nums)
        while nums.count(mode) != 0:
            nums.remove(mode)

    result = nums[0] * nums[1] * nums[2]

    print(result)