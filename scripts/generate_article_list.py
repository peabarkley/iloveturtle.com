#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
from datetime import datetime
from pathlib import Path

class ArticleListGenerator:
    def __init__(self):
        self.root_dir = Path("..")
        self.article_dir = self.root_dir / "zh" / "article"
        self.output_file = self.root_dir / "zh" / "articles.html"
        
    def get_all_articles(self):
        """获取所有文章"""
        articles = []
        if not self.article_dir.exists():
            return articles
            
        for file in sorted(self.article_dir.glob("*.zh.html"), reverse=True):
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                    # 提取标题
                    title_match = re.search(r'<h1>(.*?)</h1>', content)
                    title = title_match.group(1) if title_match else file.stem
                    
                    # 提取日期（从文件名）
                    date_str = file.stem[:8]
                    date = f"{date_str[:4]}-{date_str[4:6]}-{date_str[6:8]}"
                    
                    articles.append({
                        'file': file.name,
                        'title': title,
                        'date': date,
                        'url': f'/zh/article/{file.name}'
                    })
            except Exception as e:
                print(f"读取文件出错 {file}: {e}")
                
        return articles
    
    def generate_html(self, articles):
        """生成文章列表HTML"""
        html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>爱龟谷 · 所有文章列表</title>
    <link rel="stylesheet" href="/style.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
    <style>
        .articles-container {{
            max-width: 900px;
            margin: 40px auto;
            padding: 30px;
            background: white;
            border-radius: 24px;
            box-shadow: 0 4px 12px rgba(0,40,0,0.06);
        }}
        .articles-header {{
            text-align: center;
            margin-bottom: 40px;
        }}
        .articles-header h1 {{
            color: #1f4a1f;
            font-size: 2.5rem;
            margin-bottom: 10px;
        }}
        .articles-header p {{
            color: #5a755a;
            font-size: 1.1rem;
        }}
        .article-card {{
            padding: 20px;
            margin-bottom: 20px;
            border: 1px solid #e2eed6;
            border-radius: 16px;
            transition: all 0.2s;
        }}
        .article-card:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 16px rgba(40,80,30,0.1);
        }}
        .article-card h2 {{
            margin: 0 0 10px 0;
        }}
        .article-card h2 a {{
            color: #1f4a1f;
            text-decoration: none;
            font-size: 1.4rem;
        }}
        .article-card h2 a:hover {{
            color: #2c7a2c;
            text-decoration: underline;
        }}
        .article-meta {{
            color: #5e7e5e;
            font-size: 0.9rem;
            margin-bottom: 10px;
        }}
        .article-meta i {{
            margin-right: 5px;
        }}
        .article-stats {{
            display: flex;
            gap: 20px;
            color: #5e7e5e;
            font-size: 0.9rem;
        }}
        .pagination {{
            display: flex;
            justify-content: center;
            gap: 10px;
            margin-top: 40px;
        }}
        .pagination a {{
            padding: 8px 16px;
            background: #f0f7ea;
            color: #1f4a1f;
            text-decoration: none;
            border-radius: 8px;
        }}
        .pagination a:hover {{
            background: #c2ddb5;
        }}
        .no-articles {{
            text-align: center;
            padding: 60px;
            color: #5a755a;
        }}
    </style>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9364805564165035" crossorigin="anonymous"></script>
</head>
<body>
    <header class="header">
        <div class="container header-content">
            <div class="logo-area">
                <div class="logo-icon"><i class="fas fa-turtle"></i></div>
                <div class="logo-text">
                    <h1>爱龟谷</h1>
                    <p>turtle · 知识库 | 综合科普</p>
                </div>
            </div>
            <div class="nav-wrapper">
                <nav class="nav-links">
                    <a href="/index.html">首页</a>
                    <a href="/category/facts.html">冷知识</a>
                    <a href="/category/species.html">品种</a>
                    <a href="/category/care.html">饲养</a>
                    <a href="/category/disease.html">疾病</a>
                </nav>
                <div class="lang-switch">
                    <a href="/zh/">中文</a>
                </div>
            </div>
        </div>
    </header>

    <div class="articles-container">
        <div class="articles-header">
            <h1>📚 所有文章列表</h1>
            <p>共 {len(articles)} 篇文章 · 持续更新中</p>
        </div>
        
        <div class="articles-list">
"""
        
        if not articles:
            html += """
            <div class="no-articles">
                <i class="fas fa-turtle" style="font-size: 4rem; color: #c2ddb5; margin-bottom: 20px;"></i>
                <h2>暂无文章</h2>
                <p>正在努力采集内容，稍后再来看看吧~</p>
            </div>
"""
        else:
            for article in articles:
                html += f"""
            <div class="article-card">
                <h2><a href="{article['url']}">{article['title']}</a></h2>
                <div class="article-meta">
                    <span><i class="far fa-calendar-alt"></i> {article['date']}</span>
                </div>
            </div>
"""
        
        html += """
        </div>
    </div>

    <footer class="footer">
        <div class="container">
            <div class="footer-grid">
                <div class="footer-col"><h5>爱龟谷</h5><ul><li><a href="#">关于我们</a></li><li><a href="#">内容准则</a></li><li><a href="#">商务合作</a></li></ul></div>
                <div class="footer-col"><h5>探索</h5><ul><li><a href="/category/facts.html">冷知识库</a></li><li><a href="/category/species.html">品种大全</a></li><li><a href="/category/disease.html">疾病自诊</a></li></ul></div>
                <div class="footer-col"><h5>互动</h5><ul><li><a href="#"><i class="fab fa-weixin"></i> 公众号</a></li><li><a href="#">龟友圈</a></li><li><a href="/">English</a></li></ul></div>
            </div>
            <div class="copyright">© 2026 爱龟谷 · 乌龟综合科普库</div>
        </div>
    </footer>
</body>
</html>
"""
        
        with open(self.output_file, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"✅ 文章列表已生成: {self.output_file}")
        
    def run(self):
        print(f"\n{'='*50}")
        print(f"开始生成文章列表: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*50}")
        
        articles = self.get_all_articles()
        print(f"📊 找到 {len(articles)} 篇文章")
        
        self.generate_html(articles)
        
        print(f"\n✅ 完成！")
        print(f"📁 请访问: /zh/articles.html")

if __name__ == "__main__":
    generator = ArticleListGenerator()
    generator.run()
