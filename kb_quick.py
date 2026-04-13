#!/usr/bin/env python3
"""
知识库快速记录工具 - 简化版
使用: python3 kb_quick.py "内容" [--type note|article|daily] [--tag 标签]
"""

import sys
import os
import re
from datetime import datetime

KB_PATH = "/home/ken/.openclaw/workspace/knowledge-base"

def slugify(text):
    """将文本转为文件名安全的格式"""
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[-\s]+', '-', text)
    return text[:50]  # 限制长度

def quick_note(content, tags=None):
    """快速创建笔记"""
    # 自动生成标题（内容前20字）
    title = content[:20] + "..." if len(content) > 20 else content
    
    # 文件名: 日期-内容概要.md
    date_str = datetime.now().strftime("%Y%m%d")
    filename = f"{date_str}-{slugify(content[:15])}.md"
    filepath = os.path.join(KB_PATH, "notes", filename)
    
    # 自动生成 frontmatter
    tag_str = f"tags: {tags}\n" if tags else ""
    content_md = f"""---
date: {datetime.now().strftime("%Y-%m-%d %H:%M")}
{tag_str}---

# {title}

{content}
"""
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content_md)
    
    return filepath

def quick_daily(content):
    """快速添加到今日记录"""
    date_str = datetime.now().strftime("%Y-%m-%d")
    filepath = os.path.join(KB_PATH, "daily", f"{date_str}.md")
    
    # 如果文件不存在，创建
    if not os.path.exists(filepath):
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"# {date_str}\n\n## 记录\n\n")
    
    # 追加内容
    with open(filepath, 'a', encoding='utf-8') as f:
        f.write(f"- {datetime.now().strftime('%H:%M')} {content}\n")
    
    return filepath

def quick_inbox(url, title=None):
    """快速收藏到 inbox"""
    date_str = datetime.now().strftime("%Y%m%d")
    
    # 从URL提取域名作为标题
    if not title:
        import urllib.parse
        parsed = urllib.parse.urlparse(url)
        title = parsed.netloc or "收藏"
    
    filename = f"{date_str}-{slugify(title)}.md"
    filepath = os.path.join(KB_PATH, "inbox", filename)
    
    content = f"""---
date: {datetime.now().strftime("%Y-%m-%d %H:%M")}
source: {url}
status: unread
---

# {title}

链接: [{url}]({url})

## 摘要

(待整理...)

## 笔记

"""
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return filepath

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法:")
        print(f'  {sys.argv[0]} "记录内容" [--type note] [--tag 想法]')
        print(f'  {sys.argv[0]} "https://xxx.com" --type inbox')
        print(f'  {sys.argv[0]} "今天完成了xxx" --type daily')
        sys.exit(1)
    
    content = sys.argv[1]
    record_type = "note"
    tags = None
    
    # 解析参数
    for i, arg in enumerate(sys.argv):
        if arg == "--type" and i + 1 < len(sys.argv):
            record_type = sys.argv[i + 1]
        if arg == "--tag" and i + 1 < len(sys.argv):
            tags = sys.argv[i + 1]
    
    # 判断是否是URL
    if content.startswith("http"):
        result = quick_inbox(content)
        print(f"✅ 已收藏: {result}")
    elif record_type == "daily":
        result = quick_daily(content)
        print(f"✅ 已记录到每日: {result}")
    else:
        result = quick_note(content, tags)
        print(f"✅ 已创建笔记: {result}")
