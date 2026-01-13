"""番茄小说发布工具 - Streamlit 主程序"""
import streamlit as st
from datetime import datetime, timedelta
from core.parse_docx import parse_docx_files, preview_chapters
from core.schedule import assign_publish_times, format_publish_schedule
from core.models import PublishConfig
from core.browser import TomatoPublisher


# 页面配置
st.set_page_config(
    page_title="番茄小说发布工具",
    page_icon="🍅",
    layout="wide"
)

st.title("🍅 番茄小说批量发布工具")
st.markdown("---")

# 初始化 session state
if 'chapters' not in st.session_state:
    st.session_state.chapters = []
if 'config' not in st.session_state:
    st.session_state.config = None

# ========== 第一步：上传文件 ==========
st.header("📁 第一步：上传 docx 文件")
uploaded_files = st.file_uploader(
    "支持上传多个文件，每个文件可以是单章节或多章节",
    type=['docx'],
    accept_multiple_files=True,
    help="选择一个或多个 .docx 文件，支持批量上传"
)

if uploaded_files:
    if st.button("解析文件", type="primary"):
        with st.spinner("正在解析文件..."):
            st.session_state.chapters = parse_docx_files(uploaded_files)
        
        if st.session_state.chapters:
            st.success(f"✅ 解析成功！共 {len(st.session_state.chapters)} 个章节")
        else:
            st.error("❌ 未解析到任何章节，请检查文件格式")

# 显示解析结果
if st.session_state.chapters:
    st.markdown("---")
    st.header("📖 解析结果预览")
    
    with st.expander("查看章节列表", expanded=False):
        preview_text = preview_chapters(st.session_state.chapters, max_content_length=200)
        st.text(preview_text)
    
    # ========== 第二步：配置发布时间 ==========
    st.markdown("---")
    st.header("⏰ 第二步：配置发布时间")
    
    col1, col2 = st.columns(2)
    
    with col1:
        start_date = st.date_input(
            "起始发布日期",
            value=datetime.now().date() + timedelta(days=1),
            min_value=datetime.now().date(),
            help="选择章节开始发布的日期"
        )
    
    with col2:
        st.write("每日发布时间（可多选）")
        time_options = [
            "00:00", "01:00", "02:00", "03:00", "04:00", "05:00",
            "06:00", "07:00", "08:00", "09:00", "10:00", "11:00",
            "12:00", "13:00", "14:00", "15:00", "16:00", "17:00",
            "18:00", "19:00", "20:00", "21:00", "22:00", "23:00"
        ]
        
        # 默认选择 07:00 和 19:00
        default_times = ["07:00", "19:00"]
        selected_times = st.multiselect(
            "选择发布时间点",
            options=time_options,
            default=default_times,
            help="选择每天发布章节的时间点，可多选"
        )
    
    if selected_times:
        # 生成发布计划
        config = PublishConfig(
            start_date=datetime.combine(start_date, datetime.min.time()),
            daily_times=selected_times
        )
        
        chapters_with_time = assign_publish_times(
            st.session_state.chapters.copy(),
            config
        )
        
        st.session_state.config = config
        st.session_state.chapters_with_time = chapters_with_time
        
        # 显示发布计划
        st.markdown("---")
        st.header("📅 发布计划预览")
        
        schedule_text = format_publish_schedule(chapters_with_time)
        st.text(schedule_text)
        
        # ========== 第三步：开始发布 ==========
        st.markdown("---")
        st.header("🚀 第三步：开始发布")
        
        st.warning("""
        ⚠️ 注意事项：
        1. 点击「开始发布」后，程序会自动打开浏览器
        2. 请在浏览器中**手动登录**番茄作者后台
        3. 登录成功后，程序会自动逐章发布
        4. 每章发布前会暂停，等待你确认内容无误
        5. 在控制台按回车键继续下一章
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            wait_confirm = st.checkbox("每章发布前等待确认", value=True)
        
        with col2:
            slow_mo = st.slider("操作延迟（毫秒）", 100, 1000, 300, 50, help="设置浏览器操作的速度，值越大越慢但更安全")
        
        if st.button("🚀 开始发布", type="primary", use_container_width=True):
            st.info("📢 程序正在后台运行，请查看浏览器和控制台...")
            
            try:
                # 创建发布器
                publisher = TomatoPublisher(headless=False, slow_mo=slow_mo)
                
                # 启动浏览器
                publisher.start()
                
                # 等待登录
                publisher.wait_for_login()
                
                # 发布所有章节
                publisher.publish_all(
                    st.session_state.chapters_with_time,
                    wait_for_confirm=wait_confirm
                )
                
                # 关闭浏览器
                publisher.close()
                
                st.success("🎉 全部发布完成！")
                
            except Exception as e:
                st.error(f"❌ 发布过程中出错：{e}")
                st.info("请检查浏览器和控制台的错误信息")
    else:
        st.warning("⚠️ 请至少选择一个发布时间点")

else:
    st.info("👆 请先上传 docx 文件并点击解析")

# ========== 页脚 ==========
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; font-size: 12px;'>
    <p>番茄小说发布工具 v1.0 | 仅供个人学习使用</p>
</div>
""", unsafe_allow_html=True)
