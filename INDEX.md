# 本地知识库目录索引

本文档记录本地知识库的文件结构和内容索引。

**知识库位置：** `/home/ken/.openclaw/workspace/knowledge-base/`

---

## 目录结构

```
knowledge-base/
├── README.md              # 知识库使用指南
├── inbox/                 # 待处理的文章/链接
├── articles/              # 已整理的文章
├── notes/                 # 个人笔记
├── daily/                 # 每日记录
└── templates/             # 笔记模板
    ├── note.md
    └── article.md
```

---

## 文件清单

### 根目录

| 文件名 | 说明 |
|--------|------|
| `README.md` | 知识库使用指南，包含快速开始命令 |

### inbox/ 待处理

| 文件名 | 说明 |
|--------|------|
| （空） | 待添加待处理文章 |

### articles/ 已整理文章

| 文件名 | 说明 |
|--------|------|
| （空） | 待添加整理后的文章 |

### notes/ 个人笔记

| 文件名 | 创建时间 | 说明 |
|--------|----------|------|
| `知识库测试.md` | 2026-03-25 | 知识库功能测试笔记 |

### daily/ 每日记录

| 文件名 | 日期 | 说明 |
|--------|------|------|
| `2026-03-25.md` | 2026-03-25 | 每日记录 |

### templates/ 模板

| 文件名 | 说明 |
|--------|------|
| `note.md` | 笔记模板 |
| `article.md` | 文章模板 |

---

## 快速访问命令

```bash
# 进入知识库目录
cd /home/ken/.openclaw/workspace/knowledge-base

# 查看所有文件
tree -L 3

# 查看最新笔记
ls -lt notes/

# 查看最新每日记录
ls -lt daily/
```

---

## 使用方式

### 通过飞书（推荐）

直接发送消息：
- `收藏 https://xxx.com` - 保存文章链接
- `记录：xxx` - 记录想法
- `搜索 xxx` - 搜索知识库内容

### 通过命令行

```bash
# 创建新笔记
echo "# 新笔记标题" > notes/新笔记.md

# 创建每日记录
echo "# $(date +%Y-%m-%d)" > daily/$(date +%Y-%m-%d).md
```

---

## 文件格式

所有文件均为 **Markdown (.md)** 格式，支持：
- 标题、列表、表格
- 代码块
- 链接、图片
- 任务列表

---

*文档位置：/home/ken/.openclaw/workspace/knowledge-base/INDEX.md*
*更新时间：2026-03-26*
