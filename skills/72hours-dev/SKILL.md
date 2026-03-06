# 72Hours 代码版本管理

## 项目结构

```
72hours/
├── src/
│   ├── config/
│   │   └── GameConfig.ts      # 游戏配置（压强、时间、身份等）
│   ├── server/
│   │   ├── index.ts           # 服务器入口
│   │   ├── routes/
│   │   │   ├── games.ts       # 游戏路由
│   │   │   └── config.ts      # 配置路由
│   │   └── services/
│   │       └── gameService.ts # 游戏服务
│   ├── narrative/
│   │   └── EmergentNarrativeEngine.ts  # 叙事引擎
│   └── game/
│       ├── Game72Hours.ts     # 游戏主类
│       ├── Player.ts          # 玩家类
│       └── NPC.ts             # NPC类
├── shared/
│   └── types/
│       └── index.ts           # 共享类型
├── client/
│   └── src/
│       ├── App.tsx
│       └── components/
└── dist/                      # 构建输出
```

## 关键配置（GameConfig.ts）

### 环境压强
- `INITIAL_PRESSURE: 10` - 起始压强 10/20
- `PRESSURE_PER_TURN: 1.5` - 每回合增加 1.5
- `MAX_PRESSURE: 20` - 压强上限

### 游戏时间
- `START_DATE: '1851-01-08T18:00:00'` - 金田起义前72小时
- `HOURS_PER_TURN: 2` - 每回合2小时
- `MAX_TURNS: 36` - 总回合数

### 玩家身份（6个）
- `scholar` - 穷酸书生
- `farmer` - 憨厚农民
- `merchant` - 精明商人
- `soldier` - 退伍老兵
- `doctor` - 江湖郎中
- `bandit` - 绿林好汉

## Prompt 传入信息

叙事生成时传入：
1. 游戏时间（1851年1月8日 18:00 开始，每回合+2小时）
2. 环境压强（10/20 起始，每回合+1.5）
3. 玩家身份中文名
4. 玩家执念
5. 玩家状态（恐惧/攻击性/饥饿/伤势）
6. 当前NPC信息（名称、执念、特质）
7. 历史记录（前3回合的叙事和选择）

## 版本管理原则

1. **所有配置从 GameConfig 读取**，禁止硬编码
2. **保持原有代码结构**，不做简化
3. **修改前确认需求**，不自主改动
4. **本地和服务器代码保持一致**

## 部署流程

1. 本地修改代码
2. 构建：`npm run build`
3. 同步到服务器
4. 重启服务
