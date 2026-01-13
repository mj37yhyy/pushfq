"""发布时间调度模块"""
from datetime import datetime, timedelta
from typing import List
from core.models import Chapter, PublishConfig


def assign_publish_times(chapters: List[Chapter], config: PublishConfig) -> List[Chapter]:
    """
    为章节分配发布时间
    
    规则：
    - 按顺序依次分配发布时间
    - 每天有多个时间点（如 07:00、19:00）
    - 超出当天时间点则顺延到下一天
    
    Args:
        chapters: 章节列表
        config: 发布配置
        
    Returns:
        已分配发布时间的章节列表
    """
    if not chapters or not config.daily_times:
        return chapters
    
    # 排序每日发布时间
    sorted_times = sorted(config.daily_times)
    
    current_date = config.start_date
    time_index = 0
    
    for chapter in chapters:
        # 解析时间
        hour, minute = map(int, sorted_times[time_index].split(':'))
        
        # 组合日期和时间
        publish_datetime = datetime(
            year=current_date.year,
            month=current_date.month,
            day=current_date.day,
            hour=hour,
            minute=minute
        )
        
        chapter.publish_time = publish_datetime
        
        # 移动到下一个时间点
        time_index += 1
        if time_index >= len(sorted_times):
            # 当天时间点用完，顺延到下一天
            time_index = 0
            current_date += timedelta(days=1)
    
    return chapters


def format_publish_schedule(chapters: List[Chapter]) -> str:
    """
    格式化发布计划预览
    
    Args:
        chapters: 已分配发布时间的章节列表
        
    Returns:
        格式化的发布计划文本
    """
    if not chapters:
        return "暂无章节"
    
    lines = [f"发布计划（共 {len(chapters)} 章）：\n"]
    
    for chapter in chapters:
        if chapter.publish_time:
            time_str = chapter.publish_time.strftime("%Y-%m-%d %H:%M")
            lines.append(f"第 {chapter.index} 章：{chapter.title} → {time_str}")
        else:
            lines.append(f"第 {chapter.index} 章：{chapter.title} → 未设置时间")
    
    return '\n'.join(lines)
