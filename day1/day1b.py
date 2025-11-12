
def loadData(filename):
    file = open(filename)
    left = []
    right = []
    for line in file:
        l, r = line.split("   ")
        left.append(int(l))
        right.append(int(r))
    return left, right


def similarity(left, right):
    score = 0
    for index, l in enumerate(left):
        mult = 0
        for i in right:
            if i == l:
                mult = mult + 1
        score = score + (mult * l)
    return score

def main():
    left, right = loadData("day1.txt")
    sim = similarity(left,right)
    print(sim)


if __name__ == "__main__":
    main()