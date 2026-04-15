# A股实时成交数据

📊 A股实时成交数据搜索工具 - 使用 MiniMax API 获取沪深两市实时行情

## 功能特点

- ✅ **实时搜索** - 获取沪深两市最新成交数据
- ✅ **多数据源** - 聚合东方财富、财联社、钛媒体等权威财经媒体
- ✅ **简单易用** - 一行命令即可查询
- ✅ **格式化输出** - 易读的终端输出格式
- ✅ **API 扩展** - 可集成到其他项目

## 安装

### 方式一：pip 安装

```bash
pip install a-stock-realtime-data
```

### 方式二：从源码安装

```bash
git clone https://github.com/YOUR_USERNAME/a-stock-realtime-data.git
cd a-stock-realtime-data
pip install -e .
```

## 快速开始

### 配置 API Key

```bash
export MINIMAX_API_KEY="your_api_key_here"
export MINIMAX_API_HOST="https://api.minimaxi.com"  # 可选，默认就是这个
```

### 命令行使用

```bash
# 基本搜索
a-stock-search

# 自定义关键词
a-stock-search --query "沪深两市成交额"

# 指定结果数
a-stock-search -q "创业板 成交量" -n 10

# 输出 JSON 格式
a-stock-search --json

# 详细信息（含链接）
a-stock-search -v
```

### Python 代码使用

```python
from a_stock_realtime_data import search_stock_data, format_output

# 搜索数据
results = search_stock_data("沪深两市成交额 今日")

# 格式化输出
print(format_output(results))
```

## 使用示例

```
========================================
📊 A股实时成交数据
========================================
🕐 查询时间：2026-04-15 16:40

📰 最新报道：

1. 沪深两市成交额超1.5万亿元...
   📅 2026-04-14 13:08:13
   📝 钛媒体App 4月14日消息,沪深两市成交额超1.5万亿元...

2. 沪深两市今日成交额合计1.84万亿元...
   📅 2026-04-02 15:04:00
   📝 4月2日,沪深两市成交额合计1.84万亿元...

----------------------------------------
📊 数据来源：东方财富, 钛媒体, 腾讯新闻
```

## 常用搜索关键词

| 数据类型 | 搜索关键词 |
|---------|-----------|
| 沪深成交额 | `沪深两市成交额 今日` |
| 实时行情 | `A股实时行情 成交量` |
| 大盘数据 | `上证 深证 成交额` |
| 放量异动 | `沪深两市 放量 异动` |
| 北向资金 | `北向资金 南向资金` |

## API 说明

本工具使用 MiniMax Token Plan 的 web_search API。

### 环境变量

| 变量 | 必需 | 默认值 | 说明 |
|------|------|--------|------|
| `MINIMAX_API_KEY` | 是 | - | MiniMax API Key |
| `MINIMAX_API_HOST` | 否 | `https://api.minimaxi.com` | API 端点 |

### 获取 API Key

1. 访问 [MiniMax Token Plan](https://platform.minimaxi.com/subscribe/token-plan)
2. 订阅套餐并获取 API Key

## 项目结构

```
a-stock-realtime-data/
├── README.md
├── pyproject.toml
├── LICENSE
└── a_stock_realtime_data/
    ├── __init__.py
    ├── search.py        # 核心搜索逻辑
    └── cli.py          # CLI 入口
```

## 开发

```bash
# 克隆仓库
git clone https://github.com/YOUR_USERNAME/a-stock-realtime-data.git
cd a-stock-realtime-data

# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest

# 代码格式化
black a_stock_realtime_data/
ruff check a_stock_realtime_data/
```

## 免责声明

本工具仅供学习和参考之用，不构成任何投资建议。股市有风险，投资需谨慎。

## License

MIT License
