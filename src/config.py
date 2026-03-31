"""設定檔模組"""

CONFIG = {
    "app_name": "GEI Migration Test",
    "version": "1.0.0",
    "debug": False,
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "testdb"
    }
}

def get_config(key: str):
    return CONFIG.get(key)
