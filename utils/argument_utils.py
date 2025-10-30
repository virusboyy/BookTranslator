import argparse


class ArgumentUtils:
    def __init__(self):
        self.parser = argparse.ArgumentParser(description='书籍自动翻译器')
        self.parser.add_argument('--config', type=str, default='config.yaml', help='项目的整体配置文件')
        self.parser.add_argument('--model_type', type=str, default='OpenAIModel',
                                 choices=['GLMModel', 'OpenAIModel'], help='选择OpenAI还是GLM的模型')
        # self.parser.add_argument('--glm_model_url', type=str, help='CharGLM的模型访问路径')
        self.parser.add_argument('--timeout', type=int, help='API接口请求的超时时间')
        self.parser.add_argument('--model', type=str, help='OpenAI中所使用的模型名字')
        self.parser.add_argument('--api_key', type=str, help='OpenAI中的api_key')
        self.parser.add_argument('--base_url', type=str, help='OpenAI中的base_url')
        self.parser.add_argument('--book', type=str, help='需要翻译的书籍所属文件路径')
        self.parser.add_argument('--file_format', type=str, help='翻译之后生成的文件格式')

    def parse_arg(self):
        """
        解析和验证命令中的参数
        :return:
        """
        # 解析参数
        args = self.parser.parse_args()
        # 此处还可以添加一些参数的校验
        return args