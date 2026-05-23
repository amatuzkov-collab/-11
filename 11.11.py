Ist = [int(x) for x in input().split()]

command = input()

direction = command[0]
shift = int(command[1:])

n = len(Ist)
if n > 0:

    shift %= n #

    if direction == 'R':
        result = Ist[-shift:] + Ist[:-shift]
    elif direction == 'L':
        result = Ist[shift:] + Ist[:shift]
    else:
        result = Ist

else:
    result = []

print(result)