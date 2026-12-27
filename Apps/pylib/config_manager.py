"""설정 파일 작성 및 읽기와 관련된 작업을 수행하는 모듈입니다.
이 모듈은 Dictionary 형식의 설정 데이터를 JSON으로 저장하고, JSON 파일을 불러와서 Dictionary 형식으로 돌려줍니다."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class ConfigManager:
    def __init__(self, config_file: str | Path | None = None) -> None:
        self.config_file = (
            Path(config_file) if config_file is not None else Path("config.json")
        )
        self.config: dict[str, Any] = {}
        self.load()

    def load(self) -> dict[str, Any]:
        """설정 파일에서 JSON을 읽어 dict로 반환하고 self.config를 갱신합니다."""
        if not self.config_file.exists():
            self.config = {}
            return self.config

        try:
            raw_text = self.config_file.read_text(encoding="utf-8")
            if not raw_text.strip():
                self.config = {}
                return self.config
            loaded = json.loads(raw_text)
        except (OSError, json.JSONDecodeError) as exc:
            print(f"[주의] 설정 파일을 읽을 수 없습니다 ({self.config_file}): {exc}")
            self.config = {}
            return self.config

        if not isinstance(loaded, dict):
            print(
                f"[주의] 설정 파일의 최상위 구조가 JSON 객체(dict)가 아닙니다: {self.config_file}"
            )
            self.config = {}
            return self.config

        self.config = loaded
        return self.config

    def save(self, config):
        """클래스에 선언된 config_file에 설정을 저장합니다."""
        self.config = config
        with open(self.config_file, mode="w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=4)
        return self

    def rdb_config(self, profile_name, address, port, username, password, database):
        # 기존 설정이 있다면 기존 설정을 같이 불러와서 저장하도록 함
        try:
            rdb_config = self.config["rdb_config"]
        except KeyError:
            rdb_config = {}

        rdb_config[profile_name] = {
            "address": address,
            "port": port,
            "username": username,
            "password": password,
            "database": database,
        }

        self.config["rdb_config"] = rdb_config

        self.save(config=self.config)
        return self

    # 파일 경로 설정 저장 함수
    def save_file_path_setting(self, profile_name, file_path):
        file_path_settings = {}
        try:
            file_path_settings = self.config["file_path_settings"]
        except KeyError:
            pass
        file_path_settings[profile_name] = {"file_path": file_path}
        self.config["file_path_settings"] = file_path_settings
        self.save(config=self.config)
        return self

    # User-Agent 정보 저장
    def save_ua_info(self, user_agent):
        headers = {"user-agent": user_agent}
        self.config["headers"] = headers
        self.save(config=self.config)
        return self


# 모듈 직접 실행 방지
if __name__ == "__main__":
    print("이 파일을 직접 실행할 수 없습니다.")
    print("main.py를 실행하세요.")
    raise SystemExit
