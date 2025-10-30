import os
import sys

from loguru import logger

# 获取当前项目的绝对路径
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 存放项目日志目录的绝对路径
log_dir = os.path.join(root_dir, 'logs')

# 如果文件夹不存在则创建
if not os.path.exists(log_dir):
    os.mkdir(log_dir)

#定义存储日志的文件名
LOG_FILE = "translation.log"

# 定义日志类
class MyLogger:
    def __init__(self):
        log_file_path = os.path.join(log_dir, LOG_FILE)
        # 定义自己的写日志对象
        self.logger = logger
        # 清空所有设置
        self.logger.remove()
        # 添加控制台输出的格式，sys.stdout为输出到控制台，
        self.logger.add(sys.stdout, level="DEBUG",
                        format="<green>{time:YYYYMMDD HH:mm:ss}</green> | " # 颜色》时间
                               "{process.name} | " # 进程名
                               "{thread.name} | "  # 线程名
                               "<cyan>{module}</cyan>.<cyan>{function}</cyan>"  # 模块名.方法名
                               ":<cyan>{line}</cyan> | "  # 行号
                               "<level>{level}</level> | "  # 等级
                               "<level>{message}</level>")  # 日志内容

        # 输出到文件中的格式
        self.logger.add(log_file_path, level="DEBUG", encoding='UTF-8',
                        format='{time:YYYYMMDD HH:mm:ss} - '
                               "{process.name} | "
                               "{thread.name} | "
                               "{module}.{function}: {line} - {level} - {message}",
                        rotation="00:00", # 日志文件生成的规则  rotation="1 week"  rotation="1 days" rotation="10 MB"
                        retention=20  # 保留日志文件的规则
                        )
    def get_logger(self):
        return self.logger

log = MyLogger().get_logger()

if __name__ == '__main__':
    log.debug("This is a debug message.")
    log.info("This is an info message.")
    log.warning('这是一个警告')
    log.trace('xxxx')

    @log.catch
    def test():
        try:
            print(1/0)
        except ZeroDivisionError as e:
            # log.error(e)
            log.exception(e)
    test()


