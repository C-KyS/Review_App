"""
文件处理模块：负责 CSV 文件的读取和输出
"""
import pandas as pd
from typing import Optional
from io import BytesIO


class FileHandler:
    """文件处理器"""
    
    @staticmethod
    def read_csv(uploaded_file) -> Optional[pd.DataFrame]:
        """
        读取上传的 CSV 文件，自动兼容 UTF-8 和 GBK 编码
        
        Args:
            uploaded_file: Streamlit 上传的文件对象
            
        Returns:
            pd.DataFrame: 读取的数据框，失败返回 None
        """
        try:
            df = pd.read_csv(uploaded_file, encoding='utf-8')
        except UnicodeDecodeError:
            uploaded_file.seek(0)  # 重置文件指针到开头
            df = pd.read_csv(uploaded_file, encoding='gbk')
        
        return df
    
    @staticmethod
    def validate_csv_columns(df: pd.DataFrame) -> tuple[bool, list[str]]:
        """
        验证 CSV 文件是否包含必需的列
        
        Args:
            df: 数据框
            
        Returns:
            tuple[bool, list[str]]: (是否有效, 缺失的列名列表)
        """
        required_columns = ['Title', 'Abstract', 'Authors', 'Journal', 'Year', 'DOI']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        return len(missing_columns) == 0, missing_columns
    
    @staticmethod
    def get_sample_dataframe() -> pd.DataFrame:
        """
        获取示例数据框，用于生成模板
        
        Returns:
            pd.DataFrame: 示例数据
        """
        return pd.DataFrame({
            'Title': ['示例论文1', '示例论文2'],
            'Abstract': ['摘要内容...', '摘要内容...'],
            'Authors': ['张三, 李四', 'Wang, J.'],
            'Journal': ['Nature', 'Science'],
            'Year': [2024, 2022],
            'DOI': ['10.1038/xxx', '10.1126/xxx']
        })
