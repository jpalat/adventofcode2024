
def getInput(filename):
    input = open(filename)
    left = []
    right = []
    for i in input:
        l, r = i.strip().split('   ')
        print("> ",l,r)
        left.append(int(l))
        right.append(int(r))
        left.sort()
        right.sort()
    return left, right
    
def calculate_distance(left, right):
    total = 0
    for index, l in enumerate(left):
        dist = l - right[index]
        total = total + abs(dist)
    return total

def main():
    print("Hello from day1!")
    left, right = getInput("day1.txt")
    difference = calculate_distance(left, right)
    print(difference)



if __name__ == "__main__":
    main()
