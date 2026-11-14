print("Введите размер обновления в ГБ")
size = int(input())
print("Введите скорость интернета в Мбит/с")
speed = int(input())
print("Введите время установки в минутах")
install_time = int(input())
time_min = size*1024*8/speed // 60
time_sec = size*1024*8/speed % 60
time_min_all = time_min + install_time
print(f"Время скачивания: {time_min:2.0f}:{time_sec:2.0f}")
print(f"Общее время: {time_min_all:2.0f}:{time_sec:2.0f}")
