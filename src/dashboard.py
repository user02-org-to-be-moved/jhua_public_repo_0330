"""Dashboard 模組 - 用於測試未合併 branch 的遷移"""

class Dashboard:
    def __init__(self):
        self.widgets = []

    def add_widget(self, widget_name: str):
        self.widgets.append(widget_name)
        return self

    def render(self):
        return f"Dashboard with {len(self.widgets)} widgets"
