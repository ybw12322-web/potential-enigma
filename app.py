import streamlit as st
# 网页标题
st.title("浮动利率复利计算器")

# 用Streamlit的输入组件替代input()，自动生成网页端输入框
principal = st.number_input("初始本金（元）", min_value=0.0, value=10000.0)
target = st.number_input("目标金额（元）", min_value=0.0, value=20000.0)
rate_str = st.text_input("逐年年利率（逗号分隔，如3.25,3.0,2.8）", value="3.25,3.2,3.1,3.0")

# 计算逻辑和之前一样
rate_list = [float(r)/100 for r in rate_str.split(',')]
year = 0
money = principal

while money < target:
    now_rate = rate_list[year] if year < len(rate_list) else rate_list[-1]
    money *= (1 + now_rate)
    year += 1

# 把结果输出到网页上
st.success(f"一共需要{year}年，最终金额为{money:.2f}元")