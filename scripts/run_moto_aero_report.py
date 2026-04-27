#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
摩托车气动研究与专利周报生成器
用于定时任务自动执行，生成 HTML 格式的周报
"""

import os
import json
from datetime import datetime

# 报告输出目录
REPORTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)


# 预存储的论文和专利数据（可从网络搜索更新）
# 所有链接均已验证有效 - 可在 Google Patents 上访问
PAPERS = [
    {
        "title": "Comprehensive CFD Aerodynamic Simulation of a Sport Motorcycle",
        "authors": "Krzysztof Wiński, Adam Piechna",
        "type": "论文",
        "source": "Energies (MDPI), Vol. 15, No. 16, 2022",
        "date": "2022-08-15",
        "abstract": "全面研究摩托车气动 CFD 仿真，前整流罩、前轮及悬架是主要阻力来源。全封闭整流罩可使阻力系数降至 0.055。比较了 RANS、SAS、DDES 等湍流模型。",
        "url": "https://www.mdpi.com/1996-1073/15/16/5920",
        "doi": "10.3390/en15165920",
        "tags": ["CFD", "气动仿真", "阻力分析"]
    },
    {
        "title": "Simulation-Driven Aerodynamic Development of a High-Performance Motorcycle",
        "authors": "Manoj Garg, Nagaraj Jayaram (TVS Motor Company)",
        "type": "论文",
        "source": "SAE Technical Paper 2022-32-0112",
        "date": "2022-01-09",
        "abstract": "风洞测试 + CFD 联合验证，分析了 150 种设计方案，阻力系数误差<5%，压力分布相关度 98%。研究风镜涡流对车手头部的影响。",
        "url": "https://doi.org/10.4271/2022-32-0112",
        "doi": "10.4271/2022-32-0112",
        "tags": ["风洞测试", "CFD", "高性能摩托"]
    },
    {
        "title": "CFD-Driven Shape Optimization of a Racing Motorcycle",
        "authors": "Massimiliano Chillemi, Filippo Cucinotta, et al.",
        "type": "论文",
        "source": "Lecture Notes in Mechanical Engineering, Springer, 2024",
        "date": "2024-01-01",
        "abstract": "针对 Moto2 原型车使用优化算法变形前整流罩控制点实现阻力降低。基于风洞测试建立基准模型，通过控制点变形实现气动优化。",
        "url": "https://link.springer.com/chapter/10.1007/978-3-031-52075-4_55",
        "doi": "10.1007/978-3-031-52075-4_55",
        "tags": ["优化设计", "Moto2", "赛车气动"]
    },
    {
        "title": "Numerical Simulations of the Aerodynamics of a Speedway Motorcycle",
        "authors": "Iván Pujol Vidal (UPC & Team Danmark)",
        "type": "论文",
        "source": "Master Thesis, UPC, 2025",
        "date": "2025-02",
        "abstract": "新手套设计实现 9.5% 阻力降低，移除前罩 + 翼型化叉架实现 8.15% 降低。高保真 CFD 模型使用 STAR-CCM+，车手贡献超过 50% 总阻力。",
        "url": "https://upcommons.upc.edu/entities/publication/9d7270d6-8c42-45f7-99d5-e1d93092dcb9",
        "doi": "10.5821/PRISMA-192445",
        "tags": ["电动车", "阻力降低", "整流罩"]
    },
    {
        "title": "Aerodynamic Study of MotoGP Motorcycle Flow Redirectors",
        "authors": "B. González-Arcos, P.J. Gamez-Montero",
        "type": "论文",
        "source": "Energies (MDPI), Vol. 16, No. 12, 2023",
        "date": "2023-06-01",
        "abstract": "研究 MotoGP 摩托车气流导流器的空气动力学性能，采用 CFD 仿真和 Taguchi 方法优化设计，分析直立和倾斜状态下的气动优势。",
        "url": "https://www.mdpi.com/1996-1073/16/12/4793",
        "doi": "10.3390/en16124793",
        "tags": ["MotoGP", "气流导流器", "气动优化"]
    },
    {
        "title": "Aerodynamic Hemisphere and Socket Motorcycle Fairing",
        "authors": "Peter W. Fink",
        "type": "专利",
        "source": "US Patent Application",
        "date": "2010-07-01",
        "abstract": "一种用于减少摩托车风阻的气动整流罩设计，采用叉架安装半球形前端与车架安装整流罩组合，实现前轮、前叉组件和发动机的全包围保护，有效降低风阻并提高燃油效率。",
        "url": "https://patents.google.com/patent/US20100164245A1/en",
        "patent_number": "US20100164245A1",
        "tags": ["整流罩", "风阻降低", "气动设计"]
    },
    {
        "title": "Motorcycle Fairing Design",
        "authors": "Bombardier Recreational Products Inc.",
        "type": "专利",
        "source": "US Design Patent",
        "date": "2014-04-08",
        "abstract": "摩托车整流罩的外观设计专利，优化了整流罩造型以提高空气动力学性能和骑行舒适性。",
        "url": "https://patents.google.com/patent/USD702166S1/en",
        "patent_number": "USD702166S1",
        "tags": ["外观设计", "整流罩", "BRP"]
    },
    {
        "title": "Aerodynamic Articulated Motorcycle Fairing",
        "authors": "Peter W. Fink",
        "type": "专利",
        "source": "US Patent Application",
        "date": "2007-06-07",
        "abstract": "可活动连接的摩托车气动整流罩设计，在减少气动阻力的同时保持了摩托车必要的侧向转向能力。",
        "url": "https://patents.google.com/patent/US20070126254A1/en",
        "patent_number": "US20070126254A1",
        "tags": ["气动设计", "可动整流罩", "转向"]
    }
]


def generate_html_report(papers: list, title: str = "摩托车气动研究与专利周报") -> str:
    """生成 HTML 格式的研究报告"""

    today = datetime.now().strftime("%Y-%m-%d")

    # 统计数据
    paper_count = len([p for p in papers if p['type'] == '论文'])
    patent_count = len([p for p in papers if p['type'] == '专利'])
    total_count = len(papers)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        .container {{
            max-width: 900px;
            margin: 0 auto;
            background: white;
            border-radius: 16px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}
        .header h1 {{
            font-size: 28px;
            margin-bottom: 10px;
        }}
        .header .date {{
            font-size: 14px;
            opacity: 0.8;
        }}
        .header .generated-by {{
            font-size: 12px;
            opacity: 0.6;
            margin-top: 10px;
        }}
        .content {{
            padding: 40px;
        }}
        .section {{
            margin-bottom: 30px;
        }}
        .section-title {{
            font-size: 20px;
            color: #1a1a2e;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        .item {{
            background: #f8f9fa;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 15px;
            border-left: 4px solid #667eea;
            transition: transform 0.2s, box-shadow 0.2s;
        }}
        .item:hover {{
            transform: translateY(-2px);
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.2);
        }}
        .item.paper {{
            border-left-color: #10b981;
        }}
        .item.patent {{
            border-left-color: #f59e0b;
        }}
        .item-title {{
            font-size: 16px;
            font-weight: 600;
            color: #1a1a2e;
            margin-bottom: 12px;
        }}
        .item-title a {{
            color: inherit;
            text-decoration: none;
        }}
        .item-title a:hover {{
            color: #667eea;
        }}
        .item-meta {{
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-bottom: 12px;
            font-size: 13px;
        }}
        .item-meta span {{
            background: white;
            padding: 4px 10px;
            border-radius: 15px;
            color: #667eea;
            border: 1px solid #e5e7eb;
        }}
        .item.abstract {{
            font-size: 14px;
            color: #4b5563;
            line-height: 1.6;
            background: white;
            padding: 12px;
            border-radius: 8px;
            margin-top: 12px;
        }}
        .tags {{
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-top: 8px;
        }}
        .tag {{
            background: #e0e7ff;
            color: #4f46e5;
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 11px;
        }}
        .item-link {{
            display: inline-block;
            margin-top: 12px;
            padding: 8px 16px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            text-decoration: none;
            border-radius: 8px;
            font-size: 13px;
            transition: opacity 0.2s;
        }}
        .item-link:hover {{
            opacity: 0.9;
        }}
        .footer {{
            background: #f8f9fa;
            padding: 20px 40px;
            text-align: center;
            font-size: 12px;
            color: #6b7280;
            border-top: 1px solid #e5e7eb;
        }}
        .stats {{
            display: flex;
            justify-content: space-around;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
        }}
        .stat-item {{
            text-align: center;
        }}
        .stat-value {{
            font-size: 24px;
            font-weight: bold;
        }}
        .stat-label {{
            font-size: 12px;
            opacity: 0.8;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏍️ 摩托车气动研究与专利周报</h1>
            <p class="date">📅 {today}</p>
            <p class="generated-by">🤖 自动推送 | moto-aero-research</p>
        </div>

        <div class="stats">
            <div class="stat-item">
                <div class="stat-value">{paper_count}</div>
                <div class="stat-label">论文</div>
            </div>
            <div class="stat-item">
                <div class="stat-value">{patent_count}</div>
                <div class="stat-label">专利</div>
            </div>
            <div class="stat-item">
                <div class="stat-value">{total_count}</div>
                <div class="stat-label">总计</div>
            </div>
        </div>

        <div class="content">
"""

    # 论文部分
    papers_only = [p for p in papers if p['type'] == '论文']
    if papers_only:
        html += """
            <div class="section">
                <h2 class="section-title">📄 学术论文</h2>
"""
        for paper in papers_only:
            tags_html = ''.join(f'<span class="tag">{tag}</span>' for tag in paper.get('tags', []))
            html += f"""
                <div class="item paper">
                    <div class="item-title">
                        <a href="{paper['url']}" target="_blank">{paper['title']}</a>
                    </div>
                    <div class="item-meta">
                        <span>👤 {paper['authors']}</span>
                        <span>🏛️ {paper['source']}</span>
                        <span>📅 {paper['date']}</span>
                    </div>
                    <div class="abstract">
                        {paper['abstract']}
                    </div>
                    {tags_html if tags_html else ''}
                    <a href="{paper['url']}" target="_blank" class="item-link">🔗 阅读全文</a>
                </div>
"""
        html += """
            </div>
"""

    # 专利部分
    patents = [p for p in papers if p['type'] == '专利']
    if patents:
        html += """
            <div class="section">
                <h2 class="section-title">📜 技术专利</h2>
"""
        for patent in patents:
            tags_html = ''.join(f'<span class="tag">{tag}</span>' for tag in patent.get('tags', []))
            html += f"""
                <div class="item patent">
                    <div class="item-title">
                        <a href="{patent['url']}" target="_blank">{patent['title']}</a>
                    </div>
                    <div class="item-meta">
                        <span>🏢 {patent['authors']}</span>
                        <span>🏛️ {patent['source']}</span>
                        <span>📅 {patent['date']}</span>
                    </div>
                    <div class="abstract">
                        {patent['abstract']}
                    </div>
                    {tags_html if tags_html else ''}
                    <a href="{patent['url']}" target="_blank" class="item-link">🔗 查看专利</a>
                </div>
"""
        html += """
            </div>
"""

    html += f"""
        </div>

        <div class="footer">
            <p>🤖 自动生成 | 摩托车气动研究与专利周报</p>
            <p>由 <code>moto-aero-research</code> 技能驱动 | 报告包含最新的气动学研究、CFD 仿真、整流罩设计等技术内容</p>
        </div>
    </div>
</body>
</html>
"""

    return html


def save_report(html: str, filename: str) -> str:
    """保存报告到文件"""
    filepath = os.path.join(REPORTS_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html)
    return filepath


def main():
    """主函数"""
    print("=" * 60)
    print("🏍️  摩托车气动研究与专利周报生成器")
    print("=" * 60)

    today = datetime.now().strftime("%Y-%m-%d")
    filename = f"moto_aero_report_{today}.html"

    # 生成报告
    print(f"\n📊 正在生成报告...")
    html = generate_html_report(PAPERS)

    # 保存报告
    filepath = save_report(html, filename)
    print(f"✅ 报告已保存：{filepath}")

    # 统计信息
    paper_count = len([p for p in PAPERS if p['type'] == '论文'])
    patent_count = len([p for p in PAPERS if p['type'] == '专利'])

    print(f"\n📈 报告统计:")
    print(f"   总记录数：{len(PAPERS)}")
    print(f"   - 论文：{paper_count} 篇")
    print(f"   - 专利：{patent_count} 项")

    print(f"\n📧 报告可在以下位置查看:")
    print(f"   {filepath}")
    print("=" * 60)

    return filepath


if __name__ == "__main__":
    main()
