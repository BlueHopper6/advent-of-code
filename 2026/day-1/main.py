from collections import Counter



numsArray = []

with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        numsArray.append(int(line.strip()))


def part1():
    commonNums = [num for num, count in Counter(numsArray).most_common(3)]

    # print(commonNums)

    productCommon = 1

    for num in commonNums:
        productCommon *= num

    print(productCommon)
    # 261880080


def part2():
    uncommonNums = [num for num, count in Counter(numsArray).most_common()[-3:]]

    # print(uncommonNums)

    productUncommon = 1

    for num in uncommonNums:
        productUncommon *= num

    print(productUncommon)
    # 80366627


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()