#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
摩托车气动研究与专利报告生成器
生成 HTML 格式的周报
"""

import json
from datetime import datetime

# 预存储的论文和专利数据
PAPERS = [
    {
        "title": "Comprehensive CFD Aerodynamic Simulation of a Sport Motorcycle",
        "authors": "Adam Piechna, Krzysztof Wiński",
        "type": "论文",
        "source": "Energies (MDPI)",
        "date": "2022-08-15",
        "abstract": "全面研究摩托车气动 CFD 仿真，前整流罩、前轮及悬架是主要阻力来源。全封闭整流罩可使阻力系数降至 0.055。比较了 RANS、SAS、DDES 等湍流模型。",
        "url": "https://www.mdpi.com/1996-1073/15/16/5920"
    },
    {
        "title": "Simulation-Driven Aerodynamic Development of a High-Performance Motorcycle",
        "authors": "SAE Technical Paper 2022-32-0112",
        "type": "论文",
        "source": "SAE International",
        "date": "2022-01-09",
        "abstract": "风洞测试 + CFD 联合验证，分析了 150 种设计方案，阻力系数误差<5%，压力分布相关度 98%。研究风镜涡流对车手头部的影响。",
        "url": "https://sae.org/publications/technical-papers/content/2022-32-0112"
    },
    {
        "title": "CFD-Driven Shape Optimization of a Racing Motorcycle",
        "authors": "Chillemi M.",
        "type": "论文",
        "source": "University of Messina / Moto2",
        "date": "N/A",
        "abstract": "针对 Moto2 原型车使用优化算法变形前整流罩控制点实现阻力降低。基于风洞测试建立基准模型，通过控制点变形实现气动优化。",
        "url": "https://iris.unime.it/handle/11570/3289648"
    },
    {
        "title": "Electric Motorcycle Aerodynamic Optimization",
        "authors": "Team Danmark",
        "type": "专利",
        "source": "UPC Thesis",
        "date": "N/A",
        "abstract": "新手套设计实现 9.5% 阻力降低，移除前罩 + 翼型化叉架实现 8.15% 降低。高保真 CFD 模型使用 STAR-CCM+，车手贡献超过 50% 总阻力。",
        "url": "https://upcommons.upc.edu/bitstream/2117/393241/"
    },
    {
        "title": "Computational Analysis for Enhancing Motorcycle Aerodynamics by Engine Bay Opening",
        "authors": "IIETA",
        "type": "论文",
        "source": "IIETA",
        "date": "2025-04-25",
        "abstract": "发动机舱开口设计，压力降低 12.06%，阻力降低 1.64%。分析高速运行时的气动性能，为摩托车设计师提供开发参考。",
        "url": "https://www.iieta.org/download/file/fid/173244"
    }
]

def generate_html_report(papers: list, title: str = "摩托车气动研究与专利周报") -> str:
    """生成 HTML 格式的研究报告"""

    today = datetime.now().strftime("%Y-%m-%d")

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
            gap: 15px;
            margin-bottom: 12px;
            font-size: 13px;
        }}
        .item-meta span {{
            background: white;
            padding: 4px 12px;
            border-radius: 20px;
            color: #667eea;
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
        .tag {{
            display: inline-block;
            padding: 3px 8px;
            border-radius: 4px;
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
        }}
        .tag.paper {{
            background: #d1fae5;
            color: #059669;
        }}
        .tag.patent {{
            background: #fef3c7;
            color: #d97706;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏍️ 摩托车气动研究与专利周报</h1>
            <p class="date">📅 {today}</p>
        </div>

        <div class="stats">
            <div class="stat-item">
                <div class="stat-value">{len([p for p in papers if p['type'] == '论文'])}</div>
                <div class="stat-label">论文</div>
            </div>
            <div class="stat-item">
                <div class="stat-value">{len([p for p in papers if p['type'] == '专利'])}</div>
                <div class="stat-label">专利</div>
            </div>
            <div class="stat-item">
                <div class="stat-value">{len(papers)}</div>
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
            html += f"""
                <div class="item paper">
                    <div class="item-title">
                        <a href="{paper['url']}" target="_blank">{paper['title']}</a>
                    </div>
                    <div class="item-meta">
                        <span>👤 {paper['authors']}</span>
                        <span>🏛️ {paper['source']}</span>
                        <span>📅 {paper['date']}</span>
                        <span class="tag paper">论文</span>
                    </div>
                    <div class="abstract">
                        {paper['abstract']}
                    </div>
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
            html += f"""
                <div class="item patent">
                    <div class="item-title">
                        <a href="{patent['url']}" target="_blank">{patent['title']}</a>
                    </div>
                    <div class="item-meta">
                        <span>🏢 {patent['authors']}</span>
                        <span>🏛️ {patent['source']}</span>
                        <span>📅 {patent['date']}</span>
                        <span class="tag patent">专利</span>
                    </span>
                    </div>
                    <div class="abstract">
                        {patent['abstract']}
                    </div>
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
            <p>报告包含最新的气动学研究、CFD 仿真、整流罩设计等技术内容</p>
        </div>
    </div>
</body>
</html>
"""

    return html

if __name__ == "__main__":
    # 生成报告
    html = generate_html_report(PAPERS)

    # 保存到文件
    output_file = "moto_aero_report.html"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"✅ 报告已生成：{output_file}")
    print(f"📊 共 {len(PAPERS)} 条记录")
    print(f"   - 论文：{len([p for p in PAPERS if p['type'] == '论文'])} 篇")
    print(f"   - 专利：{len([p for p in PAPERS if p['type'] == '专利'])} 项")
