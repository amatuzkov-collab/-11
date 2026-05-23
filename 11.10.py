Ist1 = [int(x) for x in input().split()]
Ist2 = [int(x) for x in input().split()]
start_pos, end_pos = map(int, input().split())

start_index = start_pos - 1
end_index = end_pos

moved_part = Ist1[start_index:end_index]
del Ist1[start_index:end_index]
Ist2.extend(moved_part[::-1])

print(Ist2, Ist1)