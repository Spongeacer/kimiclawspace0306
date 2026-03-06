# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## Notion Integration

- **Token**: [REDACTED]
- **Database**: `每日总结` (ID: 31864997-51b6-8100-86cd-de2f5468e561)
- **用途**: 每日工作进度和反思
- **定时任务**: 每天 22:00 自动创建新页面

### 脚本位置
```
/root/.openclaw/scripts/notion-daily-sync.sh
/root/.openclaw/scripts/notion-organize.sh  # 文件整理工具
```

### 手动执行
```bash
# 每日同步
/root/.openclaw/scripts/notion-daily-sync.sh

# 整理文件
/root/.openclaw/scripts/notion-organize.sh
```

### 页面模板
- 今日完成 (待办列表)
- 进行中 ( bullet 列表)
- 明日计划 (bullet 列表)
- 反思 (段落)

### 工作台结构
```
🗂️ 工作台
├── 📅 日志
│   ├── 每日总结 (数据库)
│   ├── 2026周记
│   └── 2025周记
├── 📝 创作
│   ├── AGI科幻悬疑小说
│   ├── 故事章节
│   ├── 角色小传
│   └── 写作skill
├── 💼 工作
│   ├── AIGC调研
│   ├── 视频AIGC管线规划
│   └── 面试题目
├── 📚 学习
│   ├── xG模型学习
│   └── 生活笔记
└── 🗑️ 归档
```

---

Add whatever helps you do your job. This is your cheat sheet.
