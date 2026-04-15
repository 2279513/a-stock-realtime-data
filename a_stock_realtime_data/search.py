#!/usr/bin/env python3
"""
A股实时成交数据搜索模块

使用 MiniMax web_search 搜索 A 股实时成交数据
"""

import os
import sys
import json
import argparse
from datetime import datetime
from typing import Optional

import requests


DEFAULT_API_HOST = "https://api.minimaxi.com"
DEFAULT_MAX_RESULTS = 8


def get_env(key: str, default: Optional[str] = None) -> Optional[str]:
    """获取环境变量"""
    return os.environ.get(key, default)


def search_stock_data(query: str, max_results: int = DEFAULT_MAX_RESULTS) -> dict:
    """
    搜索 A 股实时成交数据
    
    Args:
        query: 搜索关键词
        max_results: 最大结果数
        
    Returns:
        API 响应 JSON
        
    Raises:
        ValueError: 当 API Key 未设置时
        RuntimeError: 当 API 调用失败时
    """
    api_key = get_env("MINIMAX_API_KEY")
    if not api_key:
        raise ValueError(
            "MINIMAX_API_KEY environment variable is required. "
            "Set it with: export MINIMAX_API_KEY=your_api_key"
        )
    
    api_host = get_env("MINIMAX_API_HOST", DEFAULT_API_HOST)
    url = f"{api_host}/v1/coding_plan/search"
    
    payload = {"q": query, "max_results": max_results}
    
    resp = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "MM-API-Source": "Minimax-MCP"
        },
        json=payload,
        timeout=30
    )
    
    if resp.status_code != 200:
        raise RuntimeError(f"API error {resp.status_code}: {resp.text}")
    
    return resp.json()


def format_output(results: dict, verbose: bool = False) -> str:
    """
    格式化搜索结果为易读格式
    
    Args:
        results: API 响应 JSON
        verbose: 是否输出详细信息
        
    Returns:
        格式化后的字符串
    """
    organic = results.get("organic", [])
    
    if not organic:
        return "未找到相关数据，请稍后重试。"
    
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    lines = []
    lines.append("=" * 40)
    lines.append("📊 A股实时成交数据")
    lines.append("=" * 40)
    lines.append(f"🕐 查询时间：{now}")
    lines.append("")
    
    # 数据列表
    lines.append("📰 最新报道：")
    lines.append("")
    
    for i, item in enumerate(organic[:5], 1):
        title = item.get("title", "无标题")
        snippet = item.get("snippet", "")
        link = item.get("link", "")
        date = item.get("date", "")
        
        lines.append(f"{i}. {title}")
        if date:
            lines.append(f"   📅 {date}")
        if snippet:
            # 截取摘要前150字
            snippet_text = snippet[:150] + "..." if len(snippet) > 150 else snippet
            lines.append(f"   📝 {snippet_text}")
        
        if verbose and link:
            lines.append(f"   🔗 {link}")
        lines.append("")
    
    # 数据来源统计
    sources = set()
    for item in organic:
        link = item.get("link", "")
        title = item.get("title", "")
        if "eastmoney" in link or "东方财富" in title:
            sources.add("东方财富")
        elif "cls" in link or "财联社" in title:
            sources.add("财联社")
        elif "titan" in link or "钛媒体" in title:
            sources.add("钛媒体")
        elif "tencent" in link or "腾讯" in title:
            sources.add("腾讯新闻")
        elif "sina" in link or "新浪" in title:
            sources.add("新浪财经")
        elif "wsj" in link:
            sources.add("华尔街日报")
        else:
            sources.add("其他")
    
    lines.append("-" * 40)
    lines.append(f"📊 数据来源：{', '.join(sorted(sources))}")
    lines.append("")
    
    return "\n".join(lines)


def main():
    """CLI 入口"""
    parser = argparse.ArgumentParser(
        description="A股实时成交数据搜索工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s                                    # 使用默认关键词搜索
  %(prog)s --query "沪深两市成交额"            # 自定义搜索
  %(prog)s -q "创业板 成交量" -n 10           # 指定结果数
  %(prog)s --json                            # 输出原始 JSON

环境变量:
  MINIMAX_API_KEY    MiniMax API Key (必需)
  MINIMAX_API_HOST   API 主机 (默认: https://api.minimaxi.com)
        """
    )
    parser.add_argument(
        "--query", "-q",
        default="沪深两市成交额 今日 实时",
        help="搜索关键词 (默认: 沪深两市成交额 今日 实时)"
    )
    parser.add_argument(
        "--max-results", "-n",
        type=int,
        default=DEFAULT_MAX_RESULTS,
        help=f"最大结果数 (默认: {DEFAULT_MAX_RESULTS})"
    )
    parser.add_argument(
        "--json", "-j",
        action="store_true",
        help="输出原始 JSON 格式"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="输出详细信息（包括链接）"
    )
    
    args = parser.parse_args()
    
    try:
        results = search_stock_data(args.query, args.max_results)
        
        if args.json:
            print(json.dumps(results, ensure_ascii=False, indent=2))
        else:
            print(format_output(results, verbose=args.verbose))
        
    except ValueError as e:
        print(f"❌ 配置错误：{e}", file=sys.stderr)
        print("   请设置 MINIMAX_API_KEY 环境变量", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        print(f"❌ API 错误：{e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"❌ 未知错误：{e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
