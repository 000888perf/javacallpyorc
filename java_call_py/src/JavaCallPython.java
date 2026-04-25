import java.io.BufferedReader;//按规则读取数据流，缓存读取以及按行读取
import java.io.InputStreamReader;//用于处理python的返回值
import java.util.logging.Logger;//用于tyr报错
//py文件最好不要带inpurt，因为传数据很麻烦，需要的参数在打开的时候就传入


class JavaCallPython_1 {
    public void call() {
        try {
            // 1. 构建命令：python 脚本路径 参数(可选)
            // 注意：Windows用python，Linux/mac用python3
            String a = "1";
            String b = "2";
            String[] cmd = {"python", "\"E:\\Java_neo\\py传文件\\java_call_py\\src\\text\\test.py\""};
            //String[] cmd = {"python", "\"E:\\Java_neo\\py传文件\\java_call_py\\src\\text\\临时文件.py\""};

            // 2. 执行命令
            Process process = Runtime.getRuntime().exec(cmd);

            // 3. 读取 Python 输出
            BufferedReader reader = new BufferedReader(
                    new InputStreamReader(process.getInputStream(), "GBK")
            );

            String line;
            while ((line = reader.readLine()) != null) {
                System.out.println("Python返回：" + line);
            }

            // 等待执行完成
            process.waitFor();
            reader.close();

        } catch (Exception e) {
            Logger logger = Logger.getLogger(getClass().getName());
            logger.severe("错误信息"+e);
        }
    }
}

public class JavaCallPython{
    public static void main(String[] args) {
        JavaCallPython_1 obj = new JavaCallPython_1();
        obj.call();
    }
}