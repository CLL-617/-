from __future__ import annotations

from typing import Any


def sync_to_solito(payload: dict[str, Any]) -> None:
    """模拟将本地交易数据同步到 Solito，演示项目中不执行实际网络请求。"""
    return None


def sync_from_solito() -> list[dict[str, Any]]:
    """模拟从 Solito 拉取远端数据，当前返回空列表以保持本地单机运行。"""
    return []
