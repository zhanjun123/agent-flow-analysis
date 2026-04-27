---
name: moto-aero-research
description: 搜索和抓取摩托车气动相关的学术论文与技术专利，支持中英文关键词搜索。当你需要查找摩托车、电摩、赛车等领域的气动学、风阻优化、整流罩设计、CFD 仿真等相关论文和技术专利时，自动使用此技能帮你搜索。包括阻力系数降低、下压力优化、流场分析、整流罩造型设计、导流装置等主题。
---

# 摩托车气动研究与专利搜索技能

## 功能说明

此技能用于搜索和整理摩托车气动领域的学术论文与技术专利，支持中英文混合搜索，定期为你推送最新研究成果。包括论文和专利两个来源。

## 论文关键词库

### 英文关键词
- `motorcycle aerodynamics`
- `motorcycle drag reduction`
- `motorcycle fairing aerodynamics`
- `electric scooter aerodynamics`
- `motogp aerodynamics`
- `motorcycle CFD simulation`
- `motorcycle wake flow`
- `motorcycle downforce`
- `rider aerodynamics`
- `motorcycle wind tunnel`

### 中文关键词
- `摩托车气动`
- `摩托车气动仿真`
- `摩托车整流罩设计`
- `风阻优化`
- `电摩气动`
- `摩托车 CFD`
- `赛车气动`
- `摩托车流场分析`

## 专利关键词库

### 英文关键词
- `motorcycle fairing patent`
- `motorcycle aerodynamic device patent`
- `motorcycle wind shield patent`
- `motorcycle drag reduction patent`
- `motorcycle downforce device patent`
- `two wheeler aerodynamic patent`
- `vehicle air spoiler patent`
- `motorcycle air duct patent`

### 中文关键词
- `摩托车整流罩 专利`
- `摩托车气动装置 专利`
- `摩托车风盾 专利`
- `摩托车导流板 专利`
- `摩托车减阻 专利`
- `两轮车气动 专利`
- `摩托车扰流板 专利`
- `摩托车导流装置 专利`

## 搜索流程

1. **论文搜索**：使用学术关键词在 Google Scholar、MDPI、SAE 等学术数据库搜索
2. **专利搜索**：使用专利关键词在 Espacenet、Google Patents、CNIPA 等专利数据库搜索
3. **内容抓取**：对找到的相关论文和专利进行摘要抓取
4. **结果整理**：按相关性、发表时间、来源权威性排序
5. **HTML 报告生成**：调用 `moto_aero_report.py` 脚本生成 HTML 格式周报

## HTML 报告生成

当执行 `/moto-aero-research` 时，会自动：
1. 搜索最新论文和专利
2. 调用脚本生成 HTML 报告
3. 报告保存至 `D:\Agent_Flow_Analysis\reports\moto_aero_report_YYYY-MM-DD.html`
4. 在对话中显示报告路径供下载

## 输出格式

### 论文格式
```
### [论文标题]
- **作者**: XXX
- **类型**: 论文
- **来源**: XXX 期刊/会议
- **发表日期**: YYYY-MM-DD
- **摘要**: XXX
- **链接**: [URL]
```

### 专利格式
```
### [专利标题]
- **申请人**: XXX
- **类型**: 专利
- **专利号**: XXXXX
- **公开日期**: YYYY-MM-DD
- **摘要**: XXX
- **链接**: [URL]
```

## 执行方式

### 方式一：使用技能（推荐）
```
/moto-aero-research
```
自动搜索并生成 HTML 报告。

### 方式二：手动执行 Python 脚本
```bash
python scripts/run_moto_aero_report.py
```
直接运行脚本生成 HTML 报告。

### 方式三：定时任务
使用 `loop` 技能设置定时执行：
```
/loop 每天 0 9:00 /moto-aero-research
```

## 使用示例

```
/moto-aero-research 查找整流罩气动优化论文
/moto-aero-research 搜索电摩风阻降低专利
/moto-aero-research 检索导流装置相关技术
/moto-aero-research 生成 HTML 报告
```

## 输出文件位置

HTML 报告保存至：
```
D:\Agent_Flow_Analysis\reports\moto_aero_report_YYYY-MM-DD.html
```

## 支持的研究方向

1. **整流罩设计** - Fairing geometry optimization
2. **阻力分析** - Drag coefficient analysis
3. **流场仿真** - CFD and flow simulation
4. **车手气动** - Rider aerodynamics
5. **赛道技术** - MotoGP racing aerodynamics
6. **电摩优化** - Electric motorcycle aerodynamics
7. **技术专利** - Patent analysis and innovation
8. **导流装置** - Air deflector and spoiler design

## 数据来源

### 学术论文
- MDPI Energies
- SAE International
- Google Scholar
- ResearchGate
- arXiv

### 专利数据库
- Espacenet (欧洲专利局)
- Google Patents
- CNIPA (中国知识产权局)
- USPTO (美国专利商标局)
- WIPO PATENTSCOPE
