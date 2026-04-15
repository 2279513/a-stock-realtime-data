"""
A股实时成交数据搜索工具

使用 MiniMax web_search API 获取 A 股实时行情数据
"""

__version__ = "0.1.0"

from .search import search_stock_data, format_output

__all__ = ["search_stock_data", "format_output"]
