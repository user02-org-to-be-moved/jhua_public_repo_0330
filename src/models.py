"""資料模型"""

class Project:
    def __init__(self, name: str, version: str):
        self.name = name
        self.version = version

    def __repr__(self):
        return f"Project({self.name}, v{self.version})"

class Task:
    def __init__(self, title: str, status: str = "open"):
        self.title = title
        self.status = status
