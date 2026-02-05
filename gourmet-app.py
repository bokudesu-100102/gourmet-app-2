import streamlit as st
import folium
from streamlit_folium import st_folium
from st_click_detector import click_detector
import uuid

# --- 1. 設定 & セッション状態 ---
st.set_page_config(page_title="正直グルメ - Honest Guide", layout="wide")

if 'selected_shop_id' not in st.session_state:
    st.session_state['selected_shop_id'] = None
if 'show_teppan' not in st.session_state:
    st.session_state['show_teppan'] = True
if 'show_anaba' not in st.session_state:
    st.session_state['show_anaba'] = True
if 'filter_key' not in st.session_state:
    st.session_state['filter_key'] = str(uuid.uuid4())

USER_LOCATION = [35.6612, 139.6672]

# --- 2. モックデータ (17店舗) ---
RESTAURANTS = [
    # --- カレー ---
    {
        "id": 1, "name": "キッチン南海", "min": 3, "type": "TEPPAN", "genre": "カレー",
        "lat": 35.6608, "lng": 139.6680,
        "badge": "👑 言及1200件", "reputation": "リピート45%",
        "warnings": ["行列20分", "相席必須"],
        "icon_color": "orange"
    },
    {
        "id": 2, "name": "マジックスパイス", "min": 8, "type": "TEPPAN", "genre": "カレー",
        "lat": 35.6595, "lng": 139.6695,
        "badge": "👑 言及5000件", "reputation": "リピート30%",
        "warnings": ["システム複雑", "激辛注意"],
        "icon_color": "orange"
    },
    {
        "id": 3, "name": "路地裏 SAMURAI", "min": 6, "type": "ANABA", "genre": "カレー",
        "lat": 35.6625, "lng": 139.6685,
        "badge": "🗝️ 言及200件", "reputation": "リピート90%",
        "warnings": ["提供遅い", "野菜で満腹"],
        "icon_color": "darkblue"
    },
    # --- カフェ ---
    {
        "id": 4, "name": "JAZZ喫茶 マサコ", "min": 6, "type": "ANABA", "genre": "カフェ",
        "lat": 35.6620, "lng": 139.6660,
        "badge": "🗝️ 言及15件", "reputation": "リピート85%",
        "warnings": ["店主無口", "PC禁止"],
        "icon_color": "darkblue"
    },
    {
        "id": 5, "name": "ベアポンド", "min": 5, "type": "ANABA", "genre": "カフェ",
        "lat": 35.6630, "lng": 139.6655,
        "badge": "🗝️ 言及50件", "reputation": "リピート95%",
        "warnings": ["撮影禁止", "長居厳禁"],
        "icon_color": "darkblue"
    },
    {
        "id": 6, "name": "ビオ オジヤン", "min": 2, "type": "TEPPAN", "genre": "カフェ",
        "lat": 35.6605, "lng": 139.6665,
        "badge": "👑 言及800件", "reputation": "リピート40%",
        "warnings": ["若者満席", "ガヤガヤ"],
        "icon_color": "orange"
    },
    # --- 中華 ---
    {
        "id": 7, "name": "珉亭（みんてい）", "min": 5, "type": "TEPPAN", "genre": "中華",
        "lat": 35.6600, "lng": 139.6690,
        "badge": "👑 言及3000件", "reputation": "リピート50%",
        "warnings": ["床ヌルヌル", "2階座敷"],
        "icon_color": "orange"
    },
    {
        "id": 8, "name": "中華 丸長", "min": 7, "type": "ANABA", "genre": "中華",
        "lat": 35.6635, "lng": 139.6690,
        "badge": "🗝️ 言及5件", "reputation": "リピート98%",
        "warnings": ["提供30分", "壁メニュー"],
        "icon_color": "darkblue"
    },
    {
        "id": 9, "name": "鶏そば そると", "min": 4, "type": "TEPPAN", "genre": "ラーメン",
        "lat": 35.6598, "lng": 139.6675,
        "badge": "👑 言及1500件", "reputation": "リピート60%",
        "warnings": ["あっさり系", "席狭い"],
        "icon_color": "orange"
    },
    {
        "id": 10, "name": "桑嶋", "min": 3, "type": "ANABA", "genre": "ラーメン",
        "lat": 35.6615, "lng": 139.6688,
        "badge": "🗝️ 言及80件", "reputation": "リピート75%",
        "warnings": ["数席のみ", "現金食券"],
        "icon_color": "darkblue"
    },
    # --- イタリアン ---
    {
        "id": 11, "name": "クオーレ・フォルテ", "min": 6, "type": "ANABA", "genre": "イタリアン",
        "lat": 35.6590, "lng": 139.6680,
        "badge": "🗝️ 言及300件", "reputation": "リピート80%",
        "warnings": ["立ち飲み", "ワイン必須"],
        "icon_color": "darkblue"
    },
    {
        "id": 12, "name": "ダ・ペッペ", "min": 9, "type": "TEPPAN", "genre": "イタリアン",
        "lat": 35.6580, "lng": 139.6700,
        "badge": "👑 言及2000件", "reputation": "リピート55%",
        "warnings": ["予約必須", "超賑やか"],
        "icon_color": "orange"
    },
    {
        "id": 13, "name": "洋食 フライパン", "min": 5, "type": "ANABA", "genre": "洋食",
        "lat": 35.6602, "lng": 139.6655,
        "badge": "🗝️ 言及60件", "reputation": "リピート70%",
        "warnings": ["2階", "喫煙可"],
        "icon_color": "darkblue"
    },
    # --- 居酒屋 ---
    {
        "id": 14, "name": "汁べゑ", "min": 4, "type": "TEPPAN", "genre": "居酒屋",
        "lat": 35.6610, "lng": 139.6695,
        "badge": "👑 言及4000件", "reputation": "リピート65%",
        "warnings": ["隠し扉", "声デカい"],
        "icon_color": "orange"
    },
    {
        "id": 15, "name": "よろずや", "min": 5, "type": "ANABA", "genre": "居酒屋",
        "lat": 35.6622, "lng": 139.6705,
        "badge": "🗝️ 言及20件", "reputation": "リピート92%",
        "warnings": ["電波悪い", "常連9割"],
        "icon_color": "darkblue"
    },
    {
        "id": 16, "name": "バー・ロード", "min": 2, "type": "ANABA", "genre": "バー",
        "lat": 35.6615, "lng": 139.6668,
        "badge": "🗝️ 言及10件", "reputation": "リピート88%",
        "warnings": ["メニュー無", "急階段"],
        "icon_color": "darkblue"
    },
    {
        "id": 17, "name": "ヴィレッジV", "min": 4, "type": "TEPPAN", "genre": "その他",
        "lat": 35.6628, "lng": 139.6675,
        "badge": "👑 言及2500件", "reputation": "リピート40%",
        "warnings": ["食べるの大変", "高カロリー"],
        "icon_color": "orange"
    }
]

# --- 3. UI ヘッダー ---
st.title("📍 Honest Guide Mock")

# ジャンル選択
all_genres = ["すべて"] + list(set([r["genre"] for r in RESTAURANTS]))
selected_genre = st.selectbox("ジャンルを選ぶ", all_genres, index=0)

# --- 4. フィルタリング ---
filtered_data = RESTAURANTS
if selected_genre != "すべて":
    filtered_data = [r for r in filtered_data if r["genre"] == selected_genre]

target_types = []
if st.session_state['show_teppan']:
    target_types.append("TEPPAN")
if st.session_state['show_anaba']:
    target_types.append("ANABA")

filtered_data = [r for r in filtered_data if r["type"] in target_types]

# --- 5. コントロールバー ---
teppan_opacity = "1.0" if st.session_state['show_teppan'] else "0.4"
teppan_bg = "orange" if st.session_state['show_teppan'] else "#FFCC80"
teppan_border = "2px solid #333" if st.session_state['show_teppan'] else "2px solid transparent"

anaba_opacity  = "1.0" if st.session_state['show_anaba'] else "0.4"
anaba_bg = "darkblue" if st.session_state['show_anaba'] else "#9FA8DA"
anaba_border = "2px solid #333" if st.session_state['show_anaba'] else "2px solid transparent"

buttons_html = f"""
<div style="display: flex; gap: 15px; align-items: center; margin-bottom: 5px;">
    <span style="font-weight:bold; font-size:14px; color:#555;">表示切替:</span>
    <a id="btn_teppan" style="
        background-color: {teppan_bg};
        opacity: {teppan_opacity};
        color: white;
        padding: 6px 16px;
        border-radius: 20px;
        font-weight: bold;
        text-decoration: none;
        cursor: pointer;
        border: {teppan_border};
        box-shadow: 0 2px 4px rgba(0,0,0,0.2);
        font-size: 14px;
        transition: all 0.2s;
    ">👑 鉄板</a>
    
    <a id="btn_anaba" style="
        background-color: {anaba_bg};
        opacity: {anaba_opacity};
        color: white;
        padding: 6px 16px;
        border-radius: 20px;
        font-weight: bold;
        text-decoration: none;
        cursor: pointer;
        border: {anaba_border};
        box-shadow: 0 2px 4px rgba(0,0,0,0.2);
        font-size: 14px;
        transition: all 0.2s;
    ">🗝️ 隠れ家</a>
</div>
"""

clicked_btn = click_detector(buttons_html, key=st.session_state['filter_key'])

if clicked_btn:
    if clicked_btn == "btn_teppan":
        st.session_state['show_teppan'] = not st.session_state['show_teppan']
    elif clicked_btn == "btn_anaba":
        st.session_state['show_anaba'] = not st.session_state['show_anaba']
    
    st.session_state['filter_key'] = str(uuid.uuid4())
    st.rerun()

# --- 6. 地図生成 ---
m = folium.Map(location=USER_LOCATION, zoom_start=16)
folium.Marker(USER_LOCATION, tooltip="現在地", icon=folium.Icon(color="gray", icon="user")).add_to(m)

for shop in filtered_data:
    is_active = (shop['id'] == st.session_state['selected_shop_id'])
    
    # 選択時は赤く強調
    if is_active:
        bg_color = "#FF4B4B"
        size = "40px"
        z_index = 1000
        border = "3px solid white"
        font_size = "16px"
    else:
        bg_color = shop['icon_color']
        size = "30px"
        z_index = 1
        border = "2px solid white"
        font_size = "12px"

    icon_html = f"""
    <div style="background-color: {bg_color}; color: white; border-radius: 50%; width: {size}; height: {size}; display: flex; align-items: center; justify_content: center; font-weight: bold; font-size: {font_size}; border: {border}; box-shadow: 2px 2px 5px rgba(0,0,0,0.3); z-index: {z_index}; transition: all 0.2s;">
        {shop['min']}
    </div>
    """
    
    icon = folium.DivIcon(html=icon_html)
    folium.Marker(
        [shop["lat"], shop["lng"]],
        icon=icon,
        tooltip=f"{shop['name']}"
    ).add_to(m)

map_output = st_folium(m, height=400, width="100%")

# --- 7. 地図クリック処理 ---
if map_output["last_object_clicked"]:
    clicked_lat = map_output["last_object_clicked"]["lat"]
    clicked_lng = map_output["last_object_clicked"]["lng"]
    
    found_shop_id = None
    for shop in filtered_data:
        # 判定範囲を少し広げてタップしやすくする
        if abs(shop["lat"] - clicked_lat) < 0.0002 and abs(shop["lng"] - clicked_lng) < 0.0002:
            found_shop_id = shop["id"]
            break
    
    # 新しい場所がクリックされた場合のみ更新
    if found_shop_id is not None and found_shop_id != st.session_state['selected_shop_id']:
        st.session_state['selected_shop_id'] = found_shop_id
        st.rerun()

# --- 8. カードスライダー (連動強化版) ---
selected_shop_id = st.session_state['selected_shop_id']

cards_content = ""
# カードの生成
for shop in filtered_data:
    is_active = "active" if shop['id'] == selected_shop_id else ""
    
    warn_html = ""
    for w in shop['warnings']:
        warn_html += f'<span style="background:#ffebee; color:red; padding:2px 6px; border-radius:4px; font-size:10px; margin-right:4px;">⚠️ {w}</span>'

    # ID付与 (card-1, card-2...)
    cards_content += f"""
    <a href='#' id='{shop['id']}' style='text-decoration:none; color:inherit;'>
        <div id="card-{shop['id']}" class="card {is_active}">
            <div style="font-size:10px; color:#666; margin-bottom:4px;">{shop['genre']} | 徒歩{shop['min']}分</div>
            <div style="font-weight:bold; font-size:16px; margin-bottom:4px;">{shop['name']}</div>
            <div style="font-size:12px; margin-bottom:8px; color:{shop['icon_color']}; font-weight:bold;">{shop['badge']} <span style="color:#333">× {shop['reputation']}</span></div>
            <div style="margin-bottom:8px;">{warn_html}</div>
            <div style="background-color:#eee; color:#333; text-align:center; padding:6px; border-radius:4px; font-size:12px;">タップで地図を表示</div>
        </div>
    </a>
    """

css = """
<style>
    .scroll-container {
        display: flex;
        overflow-x: auto;
        gap: 12px;
        padding: 10px 5px;
        scroll-behavior: smooth;
        -ms-overflow-style: none;
        scrollbar-width: none;
        white-space: nowrap; /* 重要: 改行防止 */
    }
    .scroll-container::-webkit-scrollbar {
        display: none;
    }
    .card {
        flex: 0 0 auto;
        display: inline-block; /* 念のため */
        width: 260px;
        background: white;
        border-radius: 12px;
        padding: 16px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border: 1px solid #ddd;
        opacity: 0.6;
        transition: transform 0.2s, opacity 0.2s;
        white-space: normal; /* カード内のテキストは折り返す */
    }
    .card:hover {
        transform: translateY(-2px);
        opacity: 0.9;
    }
    .card.active {
        border: 3px solid #FF4B4B !important;
        transform: scale(1.02);
        opacity: 1.0;
        box-shadow: 0 4px 12px rgba(255, 75, 75, 0.3);
    }
</style>
"""

# JavaScript: 自動スクロール機能
# scrollIntoView が効かない場合のために、offsetLeftを使った計算式も追加
js_scroll = ""
if selected_shop_id:
    js_scroll = f"""
    <script>
        setTimeout(function() {{
            var container = document.querySelector('.scroll-container');
            var element = document.getElementById("card-{selected_shop_id}");
            
            if(container && element) {{
                // 方法1: 標準API (autoで即時移動)
                element.scrollIntoView({{behavior: "auto", block: "center", inline: "center"}});
                
                // 方法2: 念の為の計算移動 (中央寄せ)
                // var scrollLeft = element.offsetLeft - (container.clientWidth / 2) + (element.clientWidth / 2);
                // container.scrollLeft = scrollLeft;
            }}
        }}, 200); // タイミング調整
    </script>
    """

st.markdown("### 🏠 おすすめ店舗リスト")

# 重要: keyにIDを含めることで、選択が変わるたびにコンポーネントを再作成し、JSを確実に実行させる
card_key = f"shop_cards_{selected_shop_id if selected_shop_id else 'init'}_{len(filtered_data)}"

clicked_card_id = click_detector(f"""
    {css}
    <div class="scroll-container">
        {cards_content}
    </div>
    {js_scroll}
""", key=card_key)

if clicked_card_id:
    new_id = int(clicked_card_id)
    if new_id != st.session_state['selected_shop_id']:
        st.session_state['selected_shop_id'] = new_id
        st.rerun()
