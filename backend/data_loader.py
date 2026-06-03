"""数据加载器 — 整合真实数据导入与模拟数据生成。"""

from __future__ import annotations

import backend.database as database

_has_shixun_module = False
try:
    import load_shixun_data
    _has_shixun_module = True
except ImportError:
    pass

import generate_mock_data


def load_data(sample_size: int = 2000) -> None:
    """加载数据：优先使用 shixun 真实数据，失败时回退到模拟数据。"""
    if database.table_count("users") >= 10:
        return
    if _has_shixun_module:
        try:
            load_shixun_data.build_database(sample_size=sample_size)
            return
        except Exception:
            pass
    generate_mock_data.generate_all()
