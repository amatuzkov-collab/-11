start_list = [int(input()) for _ in range(10)]

end_list = [start_list[i] + start_list[i+1] for i in range(8)]
print(end_list)     