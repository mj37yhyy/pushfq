"""数据模型定义"""
from dataclasses import dataclass
from datetime import datetime
from typing import List


@dataclass
class Chapter:
    """章节数据结构"""
    index: int  # 全局顺序
    title: str  # 章节标题
    content: str  # 章节正文
    publish_time: datetime = None  # 发布时间
    
    def __repr__(self):
        return f"Chapter(index={self.index}, title='{self.title[:20]}...', publish_time={self.publish_time})"


@dataclass
class PublishConfig:
    """发布配置"""
    start_date: datetime  # 起始日期
    daily_times: List[str]  # 每日发布时间列表，如 ["07:00", "19:00"]
    
    def __repr__(self):
        return f"PublishConfig(start_date={self.start_date.date()}, daily_times={self.daily_times})"
