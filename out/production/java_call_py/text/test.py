
import dbini
import sys
import BaiduOrcApi
import os

#声明必要函数
API_KEY = SECRET_KEY = token_url = out_url = ""   #运行时使用的参数
db_API_KEY = db_SECRET_KEY = db_token_url = db_out_url = ""   #保存配置文件的参数

#读取配置文件
def config():
    try:
        # 创建类，使用配置文件
        cal = dbini.dbini()
        # 获取配置文件
        db_API_KEY, db_SECRET_KEY, db_token_url, db_out_url ,db_map= cal.set()
        API_KEY, SECRET_KEY, token_url, out_url ,map= db_API_KEY, db_SECRET_KEY, db_token_url, db_out_url,db_map
        print("<读取配置文件成功>")
        return API_KEY, SECRET_KEY, token_url, out_url
    except Exception as e:
        print("读取配置文件异常，请检查\" db.ini \"是否存在或格式正确")
        print("<错误详情：",e,">")
        input("(按回车退出)")

#打包了一个用于打开Orc的函数
def Cal_Api(API_KEY, SECRET_KEY, token_url, out_url,map):
    try:

        #初始化Orc状态机标志符//用于判断运行状态
        running = True
        #创建类
        ocr_client = BaiduOrcApi.cal(API_KEY, SECRET_KEY, token_url, out_url)

        while running:#标志符值假运行

            #判断运行情况
            check_result = ocr_client.input_five()#如果不能获取token就返回“1”
            if check_result != 0:
                print("<出现警告，正在退出...>")
                running = False
                break
            else:
                #输入文件地址
                Address = map.strip().strip('"').strip("'")  # strip()消除指定字符串
                print("--->")
                if Address == "cs":
                    print("<使用测试图片>")
                    Address = r"C:\Users\Administrator\Desktop\Python\百度云示范文件\批注 2026-04-16 152003.jpg"

                elif Address == "td":  # 退出while
                    running = False
                    break
                if os.path.exists(Address):  # os判断地址是否有效
                    print("<地址有效>")
                    print("--->")
                    ocr_client.ORC_Use(Address)
                else:
                    print("<无效地址>")
    except Exception as e:
        print("<Orc识别错误，请检查参数格式是否正确>")
        print("<--->   错误详情：\n      ", e,">")
        input("(按回车退出)")


if __name__ == '__main__':
    API_KEY, SECRET_KEY, token_url, out_url,map = config()
    Cal_Api(API_KEY, SECRET_KEY, token_url, out_url,map)









