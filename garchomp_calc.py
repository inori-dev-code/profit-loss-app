import streamlit as st

st.title("ガブリアス専用")
st.write("性格・努力値を入力すると、レベル50時点の実数値を計算します。")

# 種族値（固定）
BASE_STATS = {
    "HP": 108,
    "攻撃": 130,
    "防御": 95,
    "特攻": 80,
    "特防": 85,
    "素早さ": 102
}

# 性格補正
def nature_modifier(stat, nature):
    if nature == "いじっぱり":
        if stat == "攻撃":
            return 1.1
    if nature == "ようき":
        if stat == "素早さ":
            return 1.1
    return 1.0

# 努力値入力
st.subheader("努力値")
ev_hp = st.slider("HP 努力値", 0, 252, 0, step=4)
ev_atk = st.slider("攻撃 努力値", 0, 252, 252, step=4)
ev_def = st.slider("防御 努力値", 0, 252, 0, step=4)
ev_spa = st.slider("特攻 努力値", 0, 252, 0, step=4)
ev_spd = st.slider("特防 努力値", 0, 252, 0, step=4)
ev_spe = st.slider("素早さ 努力値", 0, 252, 252, step=4)

# 性格選択
nature = st.selectbox("性格", ["いじっぱり", "ようき"])

# 計算
def calc_stat(base, ev, nature, stat_name):
    iv = 31
    level = 50

    if stat_name == "HP":
        return int(((base * 2 + iv + ev // 4) * level / 100) + level + 10)

    # その他（補正あり）
    value = ((base * 2 + iv + ev // 4) * level / 100) + 5
    return int(value * nature_modifier(stat_name, nature))

# 表示
st.subheader("")

stats = {
    "HP": calc_stat(BASE_STATS["HP"], ev_hp, nature, "HP"),
    "攻撃": calc_stat(BASE_STATS["攻撃"], ev_atk, nature, "攻撃"),
    "防御": calc_stat(BASE_STATS["防御"], ev_def, nature, "防御"),
    "特攻": calc_stat(BASE_STATS["特攻"], ev_spa, nature, "特攻"),
    "特防": calc_stat(BASE_STATS["特防"], ev_spd, nature, "特防"),
    "素早さ": calc_stat(BASE_STATS["素早さ"], ev_spe, nature, "素早さ")
}

import pandas as pd

st.write("計算結果（レベル50）")

df = pd.DataFrame({
    "ステータス": list(stats.keys()),
    "実数値": list(stats.values())
})

st.table(df)