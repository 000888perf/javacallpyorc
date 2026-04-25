# 接收Java传入的参数
import sys
param1 = sys.argv[1]
param2 = sys.argv[2]

# 打印结果（Java会读取这个输出）
print(f"Python收到参数：{param1}, {param2}")
print("Hello from Python!")