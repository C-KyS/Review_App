"""
论文处理模块：负责将 DataFrame 转换为模型可读的结构化文本
"""
import pandas as pd
from datetime import datetime
from typing import Tuple, List


class PaperProcessor:
    """论文数据处理器"""
    
    def __init__(self, recent_years: int = 3):
        """
        初始化处理器
        
        Args:
            recent_years: 定义"近期研究"的年数范围，默认3年
        """
        self.recent_years = recent_years
        self.current_year = datetime.now().year
    
    def process(self, df: pd.DataFrame) -> Tuple[str, List[str]]:
        """
        将DataFrame转换为模型可读的结构化文本，建立索引
        
        Args:
            df: 包含论文信息的 DataFrame
            
        Returns:
            Tuple[str, List[str]]: (处理后的文本, 参考文献列表)
        """
        processed_text = ""
        bibliography = []
        
        # 数据预处理：按年份降序排列，优先处理最新文献
        df = self._preprocess_dataframe(df.copy())
        
        for index, row in df.iterrows():
            ref_id = index + 1
            
            # 构建输入给LLM的上下文块
            entry = self._build_context_entry(ref_id, row)
            processed_text += entry + "\n---\n"
            
            # 构建参考文献列表条目
            ref_entry = self._build_bibliography_entry(ref_id, row)
            bibliography.append(ref_entry)
        
        return processed_text, bibliography
    
    def _preprocess_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """预处理 DataFrame：转换年份类型并排序"""
        df['Year'] = pd.to_numeric(df['Year'], errors='coerce').fillna(0)
        df = df.sort_values(by='Year', ascending=False)
        return df
    
    def _is_recent_study(self, year: int) -> bool:
        """判断是否为近期研究"""
        return year >= (self.current_year - self.recent_years)
    
    def _build_context_entry(self, ref_id: int, row: pd.Series) -> str:
        """构建单篇论文的上下文条目"""
        is_recent = "(Recent Study)" if self._is_recent_study(row['Year']) else ""
        
        return f"""
        [ID: {ref_id}] {is_recent}
        Title: {row['Title']}
        Year: {row['Year']}
        Abstract: {row['Abstract']}
        """
    
    def _build_bibliography_entry(self, ref_id: int, row: pd.Series) -> str:
        """构建单篇论文的参考文献条目"""
        return f"[{ref_id}] {row['Authors']}. {row['Title']}. {row['Journal']}, {row['Year']}. DOI: {row['DOI']}"
