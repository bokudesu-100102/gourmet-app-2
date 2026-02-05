import streamlit as st
import folium
from streamlit_folium import st_folium
import streamlit.components.v1 as components

# --- 1. 設定 & モックデータ ---
st.set_page_config(page_title="正直グルメ - Honest Guide", layout="wide") # 横幅を広く使う

# ユーザーの現在地（下北沢駅周辺）
USER_LOCATION = [35.6612, 139.6672]

# モックデータ (17店舗) - idをHTMLのIDとして使用します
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

# --- 2. フィルタリングUI ---
st.title("📍 Honest Guide Mock")

col_ctrl1, col_ctrl2 = st.columns([3, 2])
with col_ctrl1:
    all_genres = ["すべて"] + list(set([r["genre"] for r in RESTAURANTS]))
    selected_genre = st.radio("ジャンル", all_genres, horizontal=True)

with col_ctrl2:
    filter_type = st.radio("雰囲気", ("すべて", "👑 鉄板", "🗝️ 隠れ家"), horizontal=True)

# データの絞り込み
filtered_data = RESTAURANTS
if selected_genre != "すべて":
    filtered_data = [r for r in filtered_data if r["genre"] == selected_genre]

if "鉄板" in filter_type:
    filtered_data = [r for r in filtered_data if r["type"] == "TEPPAN"]
elif "隠れ家" in filter_type:
    filtered_data = [r for r in filtered_data if r["type"] == "ANABA"]

# --- 3. 地図表示 (Folium) ---
m = folium.Map(location=USER_LOCATION, zoom_start=16)
folium.Marker(USER_LOCATION, tooltip="現在地", icon=folium.Icon(color="gray", icon="user")).add_to(m)

for shop in filtered_data:
    # 選択時に見分けやすくするため、IDをpopupなどに入れておく
    icon_html = f"""
    <div style="background-color: {shop['icon_color']}; color: white; border-radius: 50%; width: 30px; height: 30px; display: flex; align-items: center; justify_content: center; font-weight: bold; border: 2px solid white; box-shadow: 2px 2px 5px rgba(0,0,0,0.3);">
        {shop['min']}
    </div>
    """
    icon = folium.DivIcon(html=icon_html)
    folium.Marker(
        [shop["lat"], shop["lng"]],
        icon=icon,
        tooltip=f"{shop['name']}"
    ).add_to(m)

# 地図クリック時のデータを取得
map_output = st_folium(m, height=400, width="100%")

# --- 4. クリックされた店舗の特定 ---
selected_shop_id = None
if map_output["last_object_clicked"]:
    clicked_lat = map_output["last_object_clicked"]["lat"]
    clicked_lng = map_output["last_object_clicked"]["lng"]
    # 座標でマッチング（誤差考慮）
    for shop in filtered_data:
        if abs(shop["lat"] - clicked_lat) < 0.0001 and abs(shop["lng"] - clicked_lng) < 0.0001:
            selected_shop_id = shop["id"]
            break

# --- 5. 横スクロールカード (HTML/CSS/JS Injection) ---

# カードのHTML生成
cards_html = ""
for shop in filtered_data:
    # 選択されたショップかどうかでスタイルを変える
    is_active = "active" if shop['id'] == selected_shop_id else ""
    border_style = "4px solid #ff4b4b" if is_active else "1px solid #ddd"
    bg_color = "#fff"
    
    # 警告タグの生成
    warn_html = ""
    for w in shop['warnings']:
        warn_html += f'<span style="background:#ffebee; color:red; padding:2px 6px; border-radius:4px; font-size:10px; margin-right:4px;">⚠️ {w}</span>'

    cards_html += f"""
    <div id="card-{shop['id']}" class="card {is_active}" onclick="document.getElementById('card-{shop['id']}').scrollIntoView({{behavior: 'smooth', block: 'center'}})">
        <div style="font-size:10px; color:#666; margin-bottom:4px;">{shop['genre']} | 徒歩{shop['min']}分</div>
        <div style="font-weight:bold; font-size:16px; margin-bottom:4px;">{shop['name']}</div>
        <div style="font-size:12px; margin-bottom:8px; color:{shop['icon_color']}; font-weight:bold;">{shop['badge']} <span style="color:#333">× {shop['reputation']}</span></div>
        <div style="margin-bottom:8px;">{warn_html}</div>
        <button style="width:100%; background-color:#333; color:white; border:none; padding:6px; border-radius:4px; cursor:pointer;">ここにする</button>
    </div>
    """

# CSS定義 (横スクロールの設定)
css = """
<style>
    .scroll-container {
        display: flex;
        overflow-x: auto;
        gap: 12px;
        padding: 10px 5px;
        scroll-behavior: smooth;
        /* スクロールバーを隠す（オプション） */
        -ms-overflow-style: none;  /* IE and Edge */
        scrollbar-width: none;  /* Firefox */
    }
    .scroll-container::-webkit-scrollbar {
        display: none;
    }
    .card {
        flex: 0 0 auto; /* 縮まないようにする */
        width: 260px;
        background: white;
        border-radius: 12px;
        padding: 16px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border: 1px solid #ddd;
        transition: transform 0.2s, border 0.2s;
        cursor: pointer;
    }
    .card.active {
        border: 3px solid #FF4B4B !important; /* Streamlitのプライマリーカラー */
        transform: scale(1.02);
        box-shadow: 0 4px 12px rgba(255, 75, 75, 0.3);
    }
</style>
"""

# JavaScript (選択されたカードへ自動スクロール)
js = ""
if selected_shop_id:
    js = f"""
    <script>
        // 少し遅延させてDOM描画後にスクロールを実行
        setTimeout(function() {{
            var element = document.getElementById("card-{selected_shop_id}");
            if(element) {{
                element.scrollIntoView({{behavior: "smooth", block: "nearest", inline: "center"}});
            }}
        }}, 300);
    </script>
    """

# コンポーネントとしてレンダリング
st.markdown("### 🏠 おすすめ店舗リスト")
components.html(f"""
    {css}
    <div class="scroll-container">
        {cards_html}
    </div>
    {js}
""", height=220, scrolling=False) # iframeの高さ確保

st.caption("※ 地図のピンをタップすると、該当するカードまでスクロールします。")