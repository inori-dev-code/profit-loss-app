import streamlit as st

# タイトル
st.title("利確・損切りライン自動計算（+3% / -2% 固定）")

# 買値の入力（ユーザー入力）
buy_price = st.number_input("買値を入力してください（例：859）", min_value=0, value=0)

# ボタン
if st.button("計算する"):

    # 利確3％・損切り−2％（固定）
    take_profit_rate = 1.03
    stop_loss_rate = 0.98

    # 計算
    take_profit_price = int(buy_price * take_profit_rate)
    stop_loss_price = int(buy_price * stop_loss_rate)

    # 結果表示
    st.subheader("結果")
    st.write(f"利確ライン（+3%）：**{take_profit_price} 円**")
    st.write(f"損切りライン（-2%）：**{stop_loss_price} 円**")