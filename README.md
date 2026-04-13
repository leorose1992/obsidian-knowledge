# 知识库使用指南

## 目录结构

```
knowledge-base/
├── inbox/          # 待处理的文章/链接
├── articles/       # 已整理的文章
├── notes/          # 个人笔记
├── daily/          # 每日记录
└── templates/      # 笔记模板
```

## 快速开始

### 1. 收藏文章
```
kb save "https://example.com/article" --tag 投资
```

### 2. 记录想法
```
kb note "突然想到可以用 RSI + 布林带做策略" --tag 量化
```

### 3. 搜索知识
```
kb ask "我之前看过的 CCI 策略"
```

## 飞书使用

直接发送消息：
- "收藏 https://xxx.com"
- "记录：今天发现 MACD 金叉配合成交量效果很好"
- "搜索 CCI 策略"
