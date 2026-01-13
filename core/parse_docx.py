"""docx 文件解析模块"""
import re
from typing import List
from docx import Document
from core.models import Chapter


def parse_docx_files(uploaded_files) -> List[Chapter]:
    """
    解析多个 docx 文件，返回章节列表
    
    规则：
    - 如果文件中存在「第 X 章」标题 → 按章节拆分
    - 如果不存在 → 整个文件作为一个章节
    
    Args:
        uploaded_files: Streamlit 上传的文件对象列表
        
    Returns:
        章节列表，按顺序排列
    """
    all_chapters = []
    global_index = 1
    
    for uploaded_file in uploaded_files:
        # 读取 docx 文档
        doc = Document(uploaded_file)
        
        # 提取所有段落
        paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
        
        if not paragraphs:
            continue
        
        # 检查是否包含「第 X 章」格式的标题
        chapter_pattern = re.compile(r'^第\s*[0-9一二三四五六七八九十百千万]+\s*章')
        
        # 查找所有章节标题的位置
        chapter_positions = []
        for i, para in enumerate(paragraphs):
            if chapter_pattern.match(para):
                chapter_positions.append(i)
        
        if chapter_positions:
            # 存在章节标题，按章节拆分
            for idx, pos in enumerate(chapter_positions):
                # 确定章节范围
                start = pos
                end = chapter_positions[idx + 1] if idx + 1 < len(chapter_positions) else len(paragraphs)
                
                # 提取标题和正文
                title = paragraphs[start]
                content_lines = paragraphs[start + 1:end]
                content = '\n\n'.join(content_lines)
                
                if content:  # 只添加有内容的章节
                    chapter = Chapter(
                        index=global_index,
                        title=title,
                        content=content
                    )
                    all_chapters.append(chapter)
                    global_index += 1
        else:
            # 不存在章节标题，整个文件作为一个章节
            # 使用文件名或第一行作为标题
            title = uploaded_file.name.replace('.docx', '')
            content = '\n\n'.join(paragraphs)
            
            chapter = Chapter(
                index=global_index,
                title=title,
                content=content
            )
            all_chapters.append(chapter)
            global_index += 1
    
    return all_chapters


def preview_chapters(chapters: List[Chapter], max_content_length: int = 100) -> str:
    """
    生成章节预览文本
    
    Args:
        chapters: 章节列表
        max_content_length: 正文预览最大长度
        
    Returns:
        格式化的预览文本
    """
    if not chapters:
        return "未解析到任何章节"
    
    preview_lines = [f"共解析到 {len(chapters)} 个章节：\n"]
    
    for chapter in chapters:
        content_preview = chapter.content[:max_content_length]
        if len(chapter.content) > max_content_length:
            content_preview += "..."
        
        preview_lines.append(f"【第 {chapter.index} 章】{chapter.title}")
        preview_lines.append(f"正文预览：{content_preview}\n")
    
    return '\n'.join(preview_lines)
