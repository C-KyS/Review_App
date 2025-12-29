"""
智能文献综述生成器 - 主程序入口
使用 Streamlit 构建 Web UI

运行方式: streamlit run app.py
"""
import streamlit as st

from config import MODEL_CONFIGS
from core import PaperProcessor, LLMClient
from utils import FileHandler


def init_page():
    """初始化页面配置"""
    st.set_page_config(page_title="AI 文献综述生成器", layout="wide")
    st.title("📚 智能文献综述生成器")
    st.markdown("支持自动提取观点、梳理脉络、生成带引用的学术综述。")


def render_sidebar():
    """渲染侧边栏，返回用户选择和上传的数据"""
    with st.sidebar:
        # 1. 模型选择
        st.header("1. 选择模型")
        selected_model = st.selectbox(
            "请选择 AI 模型",
            options=list(MODEL_CONFIGS.keys()),
            index=0,
            help="选择用于生成综述的 AI 模型"
        )
        st.caption(f"当前模型: {MODEL_CONFIGS[selected_model]['model']}")
        
        # 2. 数据上传
        st.header("2. 数据上传")
        st.markdown("请上传CSV文件，需包含列：Title, Abstract, Authors, Journal, Year, DOI")
        uploaded_file = st.file_uploader("上传文献列表 (CSV)", type=["csv"])
        
        # 3. 模板下载
        sample_data = FileHandler.get_sample_dataframe()
        st.download_button(
            "下载CSV模板", 
            sample_data.to_csv(index=False), 
            "template.csv"
        )
    
    return selected_model, uploaded_file


def process_and_generate(df, selected_model):
    """处理数据并生成综述"""
    with st.spinner("正在分析文献并构建脉络（可能需要几分钟）..."):
        # 1. 处理数据
        processor = PaperProcessor()
        context_text, bib_list = processor.process(df)
        
        # 2. 生成正文
        llm_client = LLMClient(MODEL_CONFIGS[selected_model])
        review_body = llm_client.generate_review(context_text)
        
        # 3. 组合最终结果
        final_output = review_body + "\n\n### 参考文献\n" + "\n".join(bib_list)
        
        return final_output


def display_results(final_output):
    """显示生成结果"""
    st.success("生成完成！")
    st.markdown("---")
    st.markdown(final_output)
    
    # 下载功能
    st.download_button(
        label="下载 Markdown 文件",
        data=final_output,
        file_name="literature_review.md",
        mime="text/markdown"
    )


def main():
    """主函数"""
    # 初始化页面
    init_page()
    
    # 渲染侧边栏
    selected_model, uploaded_file = render_sidebar()
    
    # 主界面逻辑
    if uploaded_file is not None:
        # 读取文件
        df = FileHandler.read_csv(uploaded_file)
        
        if df is None:
            st.error("文件读取失败，请检查文件格式。")
            return
        
        # 验证列
        is_valid, missing_cols = FileHandler.validate_csv_columns(df)
        if not is_valid:
            st.error(f"CSV 文件缺少必需的列: {', '.join(missing_cols)}")
            return
        
        st.info(f"成功加载 {len(df)} 篇文献。")
        
        # 数据预览
        with st.expander("查看数据预览"):
            st.dataframe(df.head())
        
        # 生成按钮
        if st.button("开始生成综述"):
            if len(df) > 0:
                final_output = process_and_generate(df, selected_model)
                display_results(final_output)
            else:
                st.error("数据为空，请检查上传的文件。")
    else:
        st.info("请在左侧上传文献数据以开始。")


if __name__ == "__main__":
    main()
