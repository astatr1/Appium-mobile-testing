from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent.resolve()
CONFIG_PATH = ROOT_DIR / "framework" / "resources" / "config.json"
TEST_DATA_PATH = ROOT_DIR / "integration" / "resources" / "test_data.json"
LOGS_PATH = ROOT_DIR / "logs"
