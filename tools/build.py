"""エアライン経営（Airline Manager）案内サイトの HTML を生成する。

使い方:
    1. 下の CONFIG を埋める（空欄のままだとページに【要記入】と表示される）
    2. python tools/build.py
    3. 生成された *.html をコミットして GitHub Pages に push

文章を直すときも、HTML ではなくこのファイルを編集して再生成してください。
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# 公開前に埋める項目
# ---------------------------------------------------------------------------
CONFIG = {
    "developer": "miiilllll",      # 開発者名（例: miiilllll）
    "email": "mil.appdev@gmail.com",          # サポート用メールアドレス
    "play_url": "",       # Google Play のストアURL（未公開なら空欄で「近日公開」表示）
    "policy_date": "2026-12-2",    # プライバシーポリシー制定日（例: 2026-12-02）
}

# 公開URL（末尾の / を付ける）。canonical・hreflang・sitemap.xml に使う
SITE_URL = "https://yu1789.github.io/miiilllll/"

LANGS = ["ja", "en", "zh"]
OG_LOCALE = {"ja": "ja_JP", "en": "en_US", "zh": "zh_CN"}
LANG_LABEL = {"ja": "日本語", "en": "English", "zh": "中文"}
HTML_LANG = {"ja": "ja", "en": "en", "zh": "zh-Hans"}
PAGES = ["index", "privacy", "support"]

T = {
    "ja": {
        "app": "エアライン経営",
        "app_sub": "Airline Manager",
        "seo_title": "エアライン経営 - 航空会社経営シミュレーションゲーム（Android）",
        "seo_desc": "航空会社の社長になって、1機の旅客機から世界的な航空会社を育てる経営シミュレーションゲーム。実在の53機種・世界244空港・25か国。路線開設、機材購入、運賃設定、ライバルとの競争、アライアンスや買収も。広告なし・オフラインで遊べるAndroidアプリ。",
        "nav": {"index": "ホーム", "privacy": "プライバシーポリシー", "support": "サポート"},
        "nav_features": "特徴", "nav_howto": "遊び方", "nav_faq": "よくある質問",
        "todo": "【要記入】",
        "desc": "実在の機材と世界の空港で、新興航空会社を世界的なメガキャリアに育てる本格経営シミュレーション。",
        "catch": "A320neo 1機から、世界の空へ。あなたの航空会社を世界一に。",
        "lead": "あなたは新しく設立された航空会社の経営者。本拠地の国と空港、最初の1機を選んでスタートします。需要の大きい路線を探し、機材を買い・リースし、座席や運賃を設計して、ライバル航空会社と旅客を奪い合いましょう。",
        "pills": ["Android 8.0 以上", "広告なし", "アプリ内課金なし", "オフラインで遊べる"],
        "play": "Google Play で入手",
        "soon": "Google Play にて近日公開",
        "stats_title": "ゲームの規模",
        "stats": [("25", "選べる本拠地の国"), ("244", "空港"), ("53", "機種"), ("32", "ミッション"), ("3", "難易度"), ("3+1", "セーブスロット＋自動保存")],
        "features_title": "主な特徴",
        "features": [
            ("世界25か国から本拠地を選べる", "日本・アメリカ・イギリス・中国・オーストラリアなど25か国。金額はその国の通貨で表示。各国にライバル航空会社が存在します。"),
            ("実在の旅客機53機種", "A320neo・737 MAX・787・A350・777X から、DC-10・747・コンコルド・An-225 まで。各機をイラストで収録。"),
            ("世界244空港・実績ベースの市場規模", "地図の空港をタップするだけで新しい路線を開設。混雑空港の発着枠、運用時間、季節ダイヤも再現。"),
            ("座席・運賃・サービスを自由に設計", "ファースト〜エコノミーの座席配置、シートピッチ、Wi-Fi・個人モニター、機内食、手荷物料金、早割、オーバーブッキング。"),
            ("生きているライバル会社", "ライバルは儲かる市場に参入し、値下げに対抗し、赤字になれば撤退・破綻・合併。他社の機材構成と路線網も見られます。"),
            ("経営の打ち手が豊富", "コードシェア、航空連合（アライアンス）の加盟・設立、ライバルの買収、ハブ空港、設備投資、燃料ヘッジ、株式上場。"),
            ("現実さながらのイベント", "原油高騰、為替変動、パンデミック、労使交渉とストライキ、地震・台風による空港閉鎖、機材の納入遅延など。"),
            ("32個のミッションと経営目標", "段階的なミッションで遊び方を自然に学べます。年次決算・企業価値ランク・ハイスコア記録あり。"),
            ("オフラインで遊べる・広告なし", "通信不要。セーブスロット3つ＋自動保存。"),
        ],
        "fleet_title": "収録機材の一例",
        "fleet_note": "ほか全53機種。機体イラストは画像生成AIで作成したものです。",
        "howto_title": "遊び方",
        "howto": [
            ("会社を設立", "会社名・本拠地の国と空港・最初の機体・難易度を選びます。"),
            ("市場を調べる", "地図の空港をタップすると距離・市場規模が分かります。路線タブの「市場一覧」も参考に。"),
            ("路線を開設", "機材を選び、便数と運賃を設定。収支予測を見ながら調整します。"),
            ("機材を増やす", "購入タブで新造・中古・リース・ローン。導入済みの仕様と同じ機体をまとめて購入することもできます。"),
            ("週を進める", "「次の週へ」「4週▶▶」で時間が進みます。重要な出来事があると止まって知らせます。"),
            ("会社を大きくする", "提携・アライアンス・買収・上場で企業価値を伸ばし、「Sランク（メガキャリア）」を目指しましょう。"),
        ],
        "howto_note": "用語集はアプリ内の「？」ボタンからいつでも見られます。",
        "faq_title": "よくある質問",
        "faq": [
            ("インターネット接続は必要ですか？", "不要です。オフラインで遊べます。"),
            ("データは引き継げますか？", "セーブデータは端末内に保存されるため、機種変更時の引き継ぎには対応していません。"),
            ("言語を切り替えたい", "端末の言語設定（または Android 13 以降のアプリごとの言語設定）に従います。日本語・英語・中国語（簡体字）に対応しています。それ以外の言語の端末では英語で表示されます。"),
            ("アプリが落ちた", "もう一度開き、左上の設定 →「不具合の報告」→「ログを共有」で開発者に送ってください。"),
            ("最初からやり直したい", "設定 →「初期化」→「最初からやり直す」。セーブスロットのデータは残ります。"),
        ],
        "privacy_title": "プライバシーポリシー",
        "privacy_intro": "「エアライン経営（Airline Manager）」（以下、本アプリ）は、利用者の個人情報を収集しません。",
        "privacy": [
            ("収集する情報", "本アプリは、氏名・メールアドレス・位置情報・端末識別子などの個人情報を収集しません。インターネットに接続せず、外部のサーバーに情報を送信しません。"),
            ("端末内に保存する情報", "ゲームの進行状況（セーブデータ）と、アプリが異常終了したときの不具合ログ（エラー内容・直前の操作・端末の機種名と Android のバージョン）を端末内にのみ保存します。"),
            ("不具合ログの共有", "不具合ログは、利用者が設定画面の「ログを共有」を自分で選んだ場合にのみ、利用者が選んだアプリ（メール等）を通じて開発者に送られます。自動で送信されることはありません。"),
            ("広告・解析ツール", "本アプリは広告や利用状況の解析ツールを使用していません。"),
            ("データの削除", "アプリをアンインストールすると、端末内のすべてのデータが削除されます。"),
            ("ポリシーの変更", "本ポリシーを変更する場合は、このページでお知らせします。"),
            ("お問い合わせ", "{contact}"),
        ],
        "established": "制定日",
        "developer": "開発者",
        "support_title": "サポート",
        "support_intro": "ご質問・ご要望・不具合のご報告は、下記の連絡先までお寄せください。",
        "contact_h": "お問い合わせ先",
        "report_h": "不具合の報告方法",
        "report": [
            "アプリをもう一度開きます。",
            "画面左上の設定を開き、「不具合の報告」を選びます。",
            "「ログを共有」を選び、メールなどのアプリで開発者に送ってください。",
        ],
        "report_note": "ログにはエラー内容・直前の操作・端末の機種名と Android のバージョンが含まれます。個人情報は含まれません。",
        "env_h": "動作環境",
        "env": ["Android 8.0 以上", "インターネット接続不要", "要求する権限なし", "対応言語：日本語・英語・中国語（簡体字）"],
        "faq_link": "よくある質問もご覧ください。",
        "disclaimer": [
            "ゲームに登場する航空会社（やまと航空・あさひ航空・ハヤブサジェット等）はすべて架空であり、実在の企業・団体とは関係ありません。",
            "機種名・メーカー名（Airbus、Boeing、Embraer 等）は各社の商標です。本アプリは各社とは無関係で、承認・推奨を受けたものではありません。",
            "空港・市場規模・機体性能などのデータは、ゲーム用に簡略化・調整した参考値です。",
            "機体イラストは画像生成AIで作成したものです。",
        ],
        "gp_tm": "Google Play は Google LLC の商標です。",
    },
    "en": {
        "app": "Airline Manager",
        "app_sub": "エアライン経営",
        "seo_title": "Airline Manager - Airline Management Simulation Game for Android",
        "seo_desc": "Run your own airline and grow it from a single jet into a global mega carrier. 53 real aircraft, 244 airports, 25 home countries. Open routes, buy and lease aircraft, set fares, beat rival airlines, join alliances and acquire competitors. No ads, plays offline on Android.",
        "nav": {"index": "Home", "privacy": "Privacy Policy", "support": "Support"},
        "nav_features": "Features", "nav_howto": "How to Play", "nav_faq": "FAQ",
        "todo": "[TO BE FILLED]",
        "desc": "Grow a start-up airline into a global mega carrier with real aircraft and airports worldwide.",
        "catch": "From a single A320neo to the world's skies. Build the airline of your dreams.",
        "lead": "You are the CEO of a newly founded airline. Pick your home country, hub airport and first aircraft. Find high-demand routes, buy and lease aircraft, design cabins and fares, and compete with rival airlines for passengers.",
        "pills": ["Android 8.0+", "No ads", "No in-app purchases", "Plays offline"],
        "play": "Get it on Google Play",
        "soon": "Coming soon to Google Play",
        "stats_title": "By the Numbers",
        "stats": [("25", "Home countries"), ("244", "Airports"), ("53", "Aircraft types"), ("32", "Missions"), ("3", "Difficulty levels"), ("3+1", "Save slots + autosave")],
        "features_title": "Features",
        "features": [
            ("Choose from 25 home countries", "Japan, the US, the UK, China, Australia and more. Money is shown in the local currency, and every country has its own rival airlines."),
            ("53 real aircraft types", "From the A320neo, 737 MAX, 787, A350 and 777X to the DC-10, 747, Concorde and An-225 — each with its own illustration."),
            ("244 airports with realistic demand", "Tap an airport on the map to open a new route. Slot-constrained airports, curfews and seasonal schedules are modeled."),
            ("Design your cabins, fares and service", "First to Economy seating, seat pitch, Wi-Fi and seatback screens, meals, baggage fees, early-bird fares and overbooking."),
            ("Rivals that fight back", "Rivals enter profitable markets, match your fare cuts, and retreat, go bankrupt or merge when they lose money. Inspect their fleets and networks."),
            ("Plenty of strategic options", "Codeshares, joining or founding an alliance, acquiring rivals, hubs, facility investments, fuel hedging and going public."),
            ("True-to-life events", "Oil price spikes, currency swings, pandemics, labor negotiations and strikes, airport closures from earthquakes and typhoons, delivery delays and more."),
            ("32 missions and business goals", "Step-by-step missions teach you the game naturally. Annual reports, company value ranks and high scores."),
            ("Offline, no ads", "No connection required. Three save slots plus autosave."),
        ],
        "fleet_title": "A Few of the Aircraft",
        "fleet_note": "53 types in total. Aircraft illustrations were created with generative AI.",
        "howto_title": "How to Play",
        "howto": [
            ("Found your airline", "Choose a company name, home country and airport, first aircraft and difficulty."),
            ("Research the market", "Tap an airport on the map to see distance and market size. The market list in the Routes tab helps too."),
            ("Open routes", "Pick an aircraft, set frequency and fares, and fine-tune using the profit forecast."),
            ("Grow your fleet", "Buy new or used, lease or finance in the Purchase tab. You can also buy several aircraft with an existing configuration at once."),
            ("Advance time", "Use \"Next week\" or \"4 weeks ▶▶\". The game pauses to tell you when something important happens."),
            ("Grow the company", "Raise your company value with partnerships, alliances, acquisitions and an IPO, and aim for S rank — a mega carrier."),
        ],
        "howto_note": "The glossary is always available from the \"?\" button in the app.",
        "faq_title": "FAQ",
        "faq": [
            ("Do I need an internet connection?", "No. The game plays completely offline."),
            ("Can I transfer my save data?", "Save data is stored only on your device, so transferring it to a new device is not supported."),
            ("How do I change the language?", "The app follows your device language (or the per-app language setting on Android 13+). Japanese, English and Simplified Chinese are supported; other languages fall back to English."),
            ("The app crashed", "Open the app again, then go to Settings (top left) → \"Report a problem\" → \"Share log\" to send it to the developer."),
            ("I want to start over", "Settings → \"Reset\" → \"Start over\". Your save slots are kept."),
        ],
        "privacy_title": "Privacy Policy",
        "privacy_intro": "Airline Manager (\"the App\") does not collect any personal information from its users.",
        "privacy": [
            ("Information we collect", "The App does not collect personal information such as names, email addresses, location or device identifiers. It does not connect to the internet and sends no information to any external server."),
            ("Information stored on your device", "The App stores your game progress (save data) and, when the App terminates unexpectedly, a crash log (error details, the last actions taken, device model and Android version) on your device only."),
            ("Sharing crash logs", "A crash log is sent to the developer only if you choose \"Share log\" in the settings screen yourself, through an app you select (such as email). Logs are never sent automatically."),
            ("Ads and analytics", "The App does not use advertising or usage analytics tools."),
            ("Deleting data", "Uninstalling the App deletes all of its data from your device."),
            ("Changes to this policy", "Any changes to this policy will be posted on this page."),
            ("Contact", "{contact}"),
        ],
        "established": "Effective date",
        "developer": "Developer",
        "support_title": "Support",
        "support_intro": "For questions, requests or bug reports, please contact us below.",
        "contact_h": "Contact",
        "report_h": "How to report a problem",
        "report": [
            "Open the app again.",
            "Open Settings at the top left and choose \"Report a problem\".",
            "Choose \"Share log\" and send it to the developer with email or another app.",
        ],
        "report_note": "The log contains error details, your last actions, device model and Android version. It contains no personal information.",
        "env_h": "Requirements",
        "env": ["Android 8.0 or later", "No internet connection required", "No permissions required", "Languages: Japanese, English, Simplified Chinese"],
        "faq_link": "See also the FAQ.",
        "disclaimer": [
            "All airlines appearing in the game are fictional and are not affiliated with any real company or organization.",
            "Aircraft and manufacturer names (Airbus, Boeing, Embraer, etc.) are trademarks of their respective owners. The App is not affiliated with, endorsed or sponsored by them.",
            "Airport, market size and aircraft performance data are simplified and adjusted for gameplay.",
            "Aircraft illustrations were created with generative AI.",
        ],
        "gp_tm": "Google Play is a trademark of Google LLC.",
    },
    "zh": {
        "app": "航空经营",
        "app_sub": "Airline Manager",
        "seo_title": "航空经营 - 航空公司经营模拟游戏（Android）",
        "seo_desc": "成为航空公司的社长，从一架客机起步，打造世界级的大型航空公司。收录53种真实机型、全球244个机场、25个国家。开设航线、购买和租赁飞机、设定票价、与对手竞争、加入联盟和收购。无广告，可离线游玩的Android游戏。",
        "nav": {"index": "首页", "privacy": "隐私政策", "support": "支持"},
        "nav_features": "特色", "nav_howto": "玩法", "nav_faq": "常见问题",
        "todo": "【待填写】",
        "desc": "使用真实机型和全球机场，把新兴航空公司打造成世界级大型航空公司的经营模拟游戏。",
        "catch": "从一架A320neo起步，飞向世界的天空。",
        "lead": "你是一家新成立航空公司的经营者。选择总部所在的国家和机场以及第一架飞机，开始经营。寻找需求旺盛的航线，购买或租赁飞机，设计座位和票价，与竞争对手争夺旅客。",
        "pills": ["Android 8.0 及以上", "无广告", "无应用内购买", "支持离线游玩"],
        "play": "在 Google Play 下载",
        "soon": "即将登陆 Google Play",
        "stats_title": "游戏规模",
        "stats": [("25", "可选总部国家"), ("244", "机场"), ("53", "机型"), ("32", "任务"), ("3", "难度"), ("3+1", "存档位＋自动保存")],
        "features_title": "主要特色",
        "features": [
            ("可从全球25个国家中选择总部", "日本、美国、英国、中国、澳大利亚等25个国家。金额以该国货币显示，各国均有竞争对手航空公司。"),
            ("53种真实客机", "从A320neo、737 MAX、787、A350、777X，到DC-10、747、协和式、An-225，每种机型都配有插画。"),
            ("全球244个机场，基于实际的市场规模", "只需点击地图上的机场即可开设新航线。还再现了繁忙机场的时刻资源、运营时间和季节航班。"),
            ("自由设计座位、票价和服务", "头等舱至经济舱的座位布局、座椅间距、Wi-Fi与个人娱乐屏、机上餐食、行李费、早鸟票、超售。"),
            ("会行动的竞争对手", "对手会进入盈利市场、应对降价，亏损时会撤退、破产或合并。还可以查看其他公司的机队和航线网络。"),
            ("丰富的经营手段", "代码共享、加入或创立航空联盟、收购对手、枢纽机场、设施投资、燃油套期保值、股票上市。"),
            ("如同现实的事件", "油价飙升、汇率波动、疫情、劳资谈判与罢工、地震和台风导致的机场关闭、飞机交付延迟等。"),
            ("32个任务与经营目标", "通过循序渐进的任务自然学会玩法。设有年度决算、企业价值等级和最高分记录。"),
            ("离线游玩・无广告", "无需联网。3个存档位＋自动保存。"),
        ],
        "fleet_title": "部分收录机型",
        "fleet_note": "共53种机型。飞机插画由生成式AI制作。",
        "howto_title": "玩法",
        "howto": [
            ("创立公司", "选择公司名称、总部国家和机场、第一架飞机以及难度。"),
            ("调查市场", "点击地图上的机场可查看距离和市场规模。也可参考航线页的“市场一览”。"),
            ("开设航线", "选择飞机，设定班次和票价，一边查看收支预测一边调整。"),
            ("扩充机队", "在购买页可选择新机、二手、租赁或贷款。也可以按已引进的配置批量购买。"),
            ("推进时间", "点击“下一周”或“4周▶▶”推进时间。发生重要事件时会暂停并通知你。"),
            ("壮大公司", "通过合作、联盟、收购和上市提升企业价值，目标是“S级（大型航空公司）”。"),
        ],
        "howto_note": "可随时通过应用内的“？”按钮查看术语表。",
        "faq_title": "常见问题",
        "faq": [
            ("需要联网吗？", "不需要，可以离线游玩。"),
            ("可以迁移存档吗？", "存档仅保存在设备内，因此不支持更换设备时迁移数据。"),
            ("想切换语言", "应用会跟随设备的语言设置（或 Android 13 及以上的应用语言设置）。支持日语、英语、简体中文，其他语言的设备将显示英语。"),
            ("应用崩溃了", "请重新打开应用，点击左上角的设置 →“报告问题”→“分享日志”，发送给开发者。"),
            ("想从头开始", "设置 →“初始化”→“从头开始”。存档位中的数据会保留。"),
        ],
        "privacy_title": "隐私政策",
        "privacy_intro": "“航空经营（Airline Manager）”（以下简称“本应用”）不会收集用户的个人信息。",
        "privacy": [
            ("收集的信息", "本应用不会收集姓名、电子邮件地址、位置信息、设备标识符等个人信息。本应用不连接互联网，也不会向任何外部服务器发送信息。"),
            ("保存在设备内的信息", "本应用仅在设备内保存游戏进度（存档）以及应用异常退出时的错误日志（错误内容、之前的操作、设备型号和 Android 版本）。"),
            ("错误日志的分享", "只有当用户在设置画面中自行选择“分享日志”时，错误日志才会通过用户选择的应用（如电子邮件）发送给开发者。日志不会被自动发送。"),
            ("广告与分析工具", "本应用不使用广告或使用情况分析工具。"),
            ("删除数据", "卸载本应用后，设备内的所有数据都会被删除。"),
            ("政策的变更", "如本政策有所变更，将在本页面公布。"),
            ("联系方式", "{contact}"),
        ],
        "established": "制定日期",
        "developer": "开发者",
        "support_title": "支持",
        "support_intro": "如有疑问、建议或问题报告，请通过以下联系方式与我们联系。",
        "contact_h": "联系方式",
        "report_h": "如何报告问题",
        "report": [
            "重新打开应用。",
            "打开左上角的设置，选择“报告问题”。",
            "选择“分享日志”，通过电子邮件等应用发送给开发者。",
        ],
        "report_note": "日志包含错误内容、之前的操作、设备型号和 Android 版本，不包含个人信息。",
        "env_h": "运行环境",
        "env": ["Android 8.0 及以上", "无需联网", "无需任何权限", "支持语言：日语、英语、简体中文"],
        "faq_link": "另请参阅常见问题。",
        "disclaimer": [
            "游戏中出现的航空公司均为虚构，与真实的企业或团体无关。",
            "机型名称和制造商名称（Airbus、Boeing、Embraer 等）是其各自所有者的商标。本应用与这些公司无关，也未获得其认可或推荐。",
            "机场、市场规模、飞机性能等数据是为游戏而简化和调整的参考值。",
            "飞机插画由生成式AI制作。",
        ],
        "gp_tm": "Google Play 是 Google LLC 的商标。",
    },
}

FLEET = [
    ("a20n", "Airbus A320neo"), ("b789", "Boeing 787-9"), ("a359", "Airbus A350-900"),
    ("a388", "Airbus A380"), ("b744", "Boeing 747-400"), ("conc", "Concorde"),
    ("e190", "Embraer E190"), ("dh8d", "De Havilland Dash 8-400"),
]


def e(s):
    return escape(s, quote=True)


def rel_path(lang, page):
    """Output path relative to site root."""
    parts = [] if lang == "ja" else [lang]
    if page != "index":
        parts.append(page)
    return "/".join(parts + ["index.html"])


def href(from_lang, from_page, to_lang, to_page, anchor=""):
    depth = rel_path(from_lang, from_page).count("/")
    prefix = "../" * depth
    target = "/".join(rel_path(to_lang, to_page).split("/")[:-1])
    url = prefix + (target + "/" if target else "")
    return (url or "./") + anchor


def abs_url(lang, page):
    return SITE_URL + rel_path(lang, page)[: -len("index.html")]


def todo(t):
    return f'<span class="todo">{e(t["todo"])}</span>'


def cfg(t, key):
    v = CONFIG[key].strip()
    return e(v) if v else todo(t)


def contact_html(t):
    email = CONFIG["email"].strip()
    if email:
        return f'<a href="mailto:{e(email)}">{e(email)}</a>'
    return todo(t)


def play_button(t):
    url = CONFIG["play_url"].strip()
    if url:
        return f'<a class="btn" href="{e(url)}" rel="noopener">{e(t["play"])}</a>'
    return f'<span class="btn disabled">{e(t["soon"])}</span>'


CUR = ' aria-current="true"'


def layout(lang, page, title, body, desc, extra_head=""):
    t = T[lang]
    a = "../" * rel_path(lang, page).count("/")
    h = lambda p, anchor="": href(lang, page, lang, p, anchor)
    nav = [
        f'<a href="{h("index", "#features")}">{e(t["nav_features"])}</a>',
        f'<a href="{h("index", "#howto")}">{e(t["nav_howto"])}</a>',
        f'<a href="{h("index", "#faq")}">{e(t["nav_faq"])}</a>',
    ]
    for p in ("support", "privacy"):
        cur = ' aria-current="page"' if p == page else ""
        nav.append(f'<a href="{h(p)}"{cur}>{e(t["nav"][p])}</a>')
    langs = "".join(
        f'<a href="{href(lang, page, l, page)}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}"'
        f'{CUR if l == lang else ""}>{LANG_LABEL[l]}</a>'
        for l in LANGS
    )
    alternates = "\n".join(
        f'  <link rel="alternate" hreflang="{HTML_LANG[l]}" href="{abs_url(l, page)}">' for l in LANGS
    ) + f'\n  <link rel="alternate" hreflang="x-default" href="{abs_url("ja", page)}">'
    og_alt = "\n".join(
        f'  <meta property="og:locale:alternate" content="{OG_LOCALE[l]}">' for l in LANGS if l != lang
    )
    disclaimer = "".join(f"<li>{e(x)}</li>" for x in t["disclaimer"])
    dev = CONFIG["developer"].strip()
    copy = f"© 2026 {e(dev)}" if dev else "© 2026"
    full_title = title if page == "index" else f"{title} | {t['app']}"
    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(full_title)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{abs_url(lang, page)}">
{alternates}
  <meta name="theme-color" content="#0B5CAD">
  <meta property="og:site_name" content="{e(t["app"])}">
  <meta property="og:title" content="{e(full_title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{abs_url(lang, page)}">
  <meta property="og:image" content="{SITE_URL}assets/og-{lang}.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="{OG_LOCALE[lang]}">
{og_alt}
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{a}assets/icon.svg" type="image/svg+xml">
  <link rel="icon" href="{a}assets/icon-192.png" sizes="192x192" type="image/png">
  <link rel="apple-touch-icon" href="{a}assets/icon-180.png">
  <link rel="stylesheet" href="{a}assets/style.css">
{extra_head}</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{h("index")}"><img src="{a}assets/icon.svg" alt="" width="32" height="32">{e(t["app"])}</a>
    <nav class="nav">{"".join(nav)}</nav>
    <div class="lang">{langs}</div>
  </div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="links"><a href="{h("index")}">{e(t["nav"]["index"])}</a><a href="{h("support")}">{e(t["nav"]["support"])}</a><a href="{h("privacy")}">{e(t["nav"]["privacy"])}</a></div>
    <ul>{disclaimer}<li>{e(t["gp_tm"])}</li></ul>
    <div>{copy}</div>
  </div>
</footer>
</body>
</html>
"""


def page_index(lang):
    t = T[lang]
    a = "../" * rel_path(lang, "index").count("/")
    pills = "".join(f'<span class="pill">{e(p)}</span>' for p in t["pills"])
    stats = "".join(f'<div class="stat"><b>{e(n)}</b><span>{e(l)}</span></div>' for n, l in t["stats"])
    feats = "".join(
        f'<div class="feature"><h3><span class="num">{i:02d}</span>{e(h)}</h3><p>{e(p)}</p></div>'
        for i, (h, p) in enumerate(t["features"], 1)
    )
    fleet = "".join(
        f'<figure><img src="{a}assets/img/{code}.webp" alt="{e(name)}" loading="lazy" width="960" height="290">'
        f"<figcaption>{e(name)}</figcaption></figure>"
        for code, name in FLEET
    )
    steps = "".join(f"<li><b>{e(h)}</b>{e(p)}</li>" for h, p in t["howto"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(ans)}</p></details>" for q, ans in t["faq"])
    body = f"""<section class="hero">
  <div class="wrap">
    <h1>{e(t["app"])}</h1>
    <p class="sub">{e(t["app_sub"])}</p>
    <p class="catch">{e(t["catch"])}</p>
    <p class="lead">{e(t["lead"])}</p>
    <div class="badges">{pills}</div>
    <div class="btn-row">{play_button(t)}</div>
    <img class="hero-plane" src="{a}assets/img/b789.webp" alt="Boeing 787-9" width="960" height="283">
  </div>
</section>
<section>
  <div class="wrap">
    <h2>{e(t["stats_title"])}</h2>
    <div class="stats">{stats}</div>
  </div>
</section>
<section class="alt" id="features">
  <div class="wrap">
    <h2>{e(t["features_title"])}</h2>
    <div class="features">{feats}</div>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>{e(t["fleet_title"])}</h2>
    <div class="fleet">{fleet}</div>
    <p class="note">{e(t["fleet_note"])}</p>
  </div>
</section>
<section class="alt" id="howto">
  <div class="wrap">
    <h2>{e(t["howto_title"])}</h2>
    <ol class="steps">{steps}</ol>
    <p class="note">{e(t["howto_note"])}</p>
  </div>
</section>
<section id="faq">
  <div class="wrap">
    <h2>{e(t["faq_title"])}</h2>
    <div class="faq">{faq}</div>
  </div>
</section>"""
    ld = {
        "@context": "https://schema.org",
        "@type": "MobileApplication",
        "name": t["app"],
        "alternateName": t["app_sub"],
        "description": t["seo_desc"],
        "url": abs_url(lang, "index"),
        "image": f"{SITE_URL}assets/og-{lang}.png",
        "applicationCategory": "GameApplication",
        "applicationSubCategory": "Simulation",
        "operatingSystem": "Android 8.0+",
        "inLanguage": ["ja", "en", "zh-Hans"],
        "author": {"@type": "Person", "name": CONFIG["developer"]} if CONFIG["developer"].strip() else None,
        "downloadUrl": CONFIG["play_url"].strip() or None,
    }
    ld = {k: v for k, v in ld.items() if v}
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}}
            for q, ans in t["faq"]
        ],
    }
    head = "".join(
        f'  <script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld, faq_ld)
    )
    return layout(lang, "index", t["seo_title"], body, t["seo_desc"], head)


def page_privacy(lang):
    t = T[lang]
    C = ": " if lang == "en" else "："
    items = "".join(
        f"<h2>{i}. {e(h)}</h2><p>{contact_html(t) if p == '{contact}' else e(p)}</p>"
        for i, (h, p) in enumerate(t["privacy"], 1)
    )
    body = f"""<div class="page"><div class="wrap">
  <h1>{e(t["privacy_title"])}</h1>
  <p class="meta">{e(t["app"])} / {e(t["app_sub"])}</p>
  <p>{e(t["privacy_intro"])}</p>
  {items}
  <div class="box">
    <div>{e(t["developer"])}{C}{cfg(t, "developer")}</div>
    <div>{e(t["established"])}{C}{cfg(t, "policy_date")}</div>
  </div>
</div></div>"""
    return layout(lang, "privacy", t["privacy_title"], body, t["privacy_intro"])


def page_support(lang):
    t = T[lang]
    C = ": " if lang == "en" else "："
    report = "".join(f"<li>{e(x)}</li>" for x in t["report"])
    env = "".join(f"<li>{e(x)}</li>" for x in t["env"])
    body = f"""<div class="page"><div class="wrap">
  <h1>{e(t["support_title"])}</h1>
  <p>{e(t["support_intro"])}</p>
  <h2>{e(t["contact_h"])}</h2>
  <div class="box">
    <div>{e(t["developer"])}{C}{cfg(t, "developer")}</div>
    <div>Email{C}{contact_html(t)}</div>
  </div>
  <h2>{e(t["report_h"])}</h2>
  <ol>{report}</ol>
  <p class="meta">{e(t["report_note"])}</p>
  <h2>{e(t["env_h"])}</h2>
  <ul>{env}</ul>
  <p><a href="{href(lang, "support", lang, "index", "#faq")}">{e(t["faq_link"])}</a></p>
</div></div>"""
    return layout(lang, "support", t["support_title"], body, t["support_intro"])


def main():
    builders = {"index": page_index, "privacy": page_privacy, "support": page_support}
    for lang in LANGS:
        for page in PAGES:
            out = ROOT / rel_path(lang, page)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(builders[page](lang), encoding="utf-8", newline="\n")
            print("wrote", out.relative_to(ROOT))
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for page in PAGES:
        alts = "".join(
            f'<xhtml:link rel="alternate" hreflang="{HTML_LANG[l]}" href="{abs_url(l, page)}"/>' for l in LANGS
        ) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{abs_url("ja", page)}"/>'
        for lang in LANGS:
            sitemap.append(f"  <url><loc>{abs_url(lang, page)}</loc>{alts}</url>")
    sitemap.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8", newline="\n")
    print("wrote sitemap.xml")
    missing = [k for k, v in CONFIG.items() if not v.strip()]
    if missing:
        print("\n未記入の項目（ページに【要記入】と表示されます）:", ", ".join(missing))


if __name__ == "__main__":
    main()
