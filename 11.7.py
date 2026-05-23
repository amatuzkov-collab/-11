number_list = [int(x) for x in input().split()]

sum_even = sum(x for x in number_list if x % 2 == 0)
sum_odd = sum(x for x in number_list if x % 2 != 0)

print(sum_even, sum_odd)