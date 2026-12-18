from dataclasses import dataclass
from datetime import datetime
import streamlit as st

st.set_page_config(page_title="RELAY-TERM // 21XX", layout="centered")

SUBJECT_MAX_CHARS = 14  # 古い端末っぽい表示幅制限（はみ出た部分はそのまま切る）


@dataclass
class MailMessage:
    sender: str
    recipient: str
    subject: str
    body: str
    timestamp: str
    is_read: bool = False

    def formatted_subject(self) -> str:
        return self.subject[:SUBJECT_MAX_CHARS]


def init_sample_mails() -> list[MailMessage]:
    return [
        MailMessage(
            sender="BAR_COUNTER",
            recipient="COURIER_01",
            subject="雨の夜のカクテルと荷物受取の件",
            body=(
                "21XX年にもなって、まだ雨の夜はカウンターに人が集まるんだね。\n"
                "重たい荷物を抱えて歩く前に、一杯ひっかけていきなよ。"
                "件名が長いと勝手に切れるらしいから短めにしといた。"
            ),
            timestamp="21XX-10-29 22:14",
            is_read=False,
        ),
        MailMessage(
            sender="STAR_WATCHER",
            recipient="COURIER_01",
            subject="星図スキャン完了（帰る場所の座標が不明）",
            body=(
                "レンズの調整、まだ少しズレてるみたい。\n"
                "崩れかけた街の明かりと、遠くの星の光が同じくらい静かに見える夜があるよね。"
                "次のルート、空が晴れてるといいね。"
            ),
            timestamp="21XX-11-02 03:47",
            is_read=False,
        ),
        MailMessage(
            sender="SYS_DAEMON",
            recipient="COURIER_01",
            subject="【通知】未登録の契約／配達依頼を受信しました",
            body=(
                "端末の空き領域に、妙なパケットが割り込んできたよ。\n"
                "※契約内容とルート選択は自己責任で。"
                "文明が傾きかけても、未読フラグだけは律儀に残るらしい。"
            ),
            timestamp="21XX-11-04 19:05",
            is_read=False,
        ),
        MailMessage(
            sender="ROUTE_SAM",
            recipient="COURIER_01",
            subject="中継回線の接続テスト＆冷えた缶コーヒー",
            body=(
                "途切れてた回線、なんとか繋がったみたい。いいね、ちゃんと届いてる。\n"
                "シェルターの棚に冷えた缶コーヒーと、古いカセットテープが残ってた。"
                "誰かが繋ぎ止めた跡なのかな。"
            ),
            timestamp="21XX-11-05 00:22",
            is_read=False,
        ),
    ]


POOL_MAILS: list[MailMessage] = [
    MailMessage(
        sender="RELAY_NODE_09",
        recipient="COURIER_01",
        subject="残響パケット：旧軌道ステーションの灯り",
        body=(
            "そっちの端末、まだ生きてるんだね。\n"
            "さっき一瞬だけ別のビーコンが重なった。たぶんもう誰もいないけど。"
        ),
        timestamp="21XX-11-06 01:18",
        is_read=False,
    ),
    MailMessage(
        sender="BAR_COUNTER",
        recipient="COURIER_01",
        subject="【追伸】さっきの客が置いていったメモ",
        body=(
            "『北側の回線はノイズが酷い。もし繋ぐなら深夜帯にしろ』だって。\n"
            "あんた宛てかどうかは知らない。"
        ),
        timestamp="21XX-11-07 23:40",
        is_read=False,
    ),
    MailMessage(
        sender="STAR_WATCHER",
        recipient="COURIER_01",
        subject="無線の向こうの小さな応答音",
        body=(
            "さっきの問い合わせ、こっちでも拾えたよ。\n"
            "星は相変わらず遠いけど、返事が返ってくるだけで少し息がしやすいね。"
        ),
        timestamp="21XX-11-09 04:09",
        is_read=False,
    ),
]


def apply_retro_theme(phosphor_color: str) -> None:
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: #090d09;
            color: {phosphor_color};
            font-family: "Courier New", Consolas, Monaco, monospace;
        }}
        h1, h2, h3, p, label, span, [data-testid="stMarkdownContainer"] div {{
            color: {phosphor_color};
            font-family: "Courier New", Consolas, Monaco, monospace !important;
            font-style: normal !important;
        }}
        [data-testid="stExpander"] summary svg {{ display: none !important; }}
        [data-testid="stExpander"] summary span[data-testid="stIconMaterial"] {{ display: none !important; }}
        .mail-table {{
            border: 1px solid {phosphor_color};
            padding: 12px 14px;
            margin: 10px 0;
            background-color: #0e150e;
            overflow-x: auto;
            line-height: 1.6;
        }}
        .mail-row {{
            display: flex;
            align-items: center;
            white-space: nowrap;
            min-width: 620px;
        }}
        .mail-header {{
            font-weight: bold;
            border-bottom: 1px solid {phosphor_color};
            padding-bottom: 6px;
            margin-bottom: 6px;
        }}
        .col-no {{ width: 44px; flex: 0 0 44px; border-right: 1px solid {phosphor_color}; padding-right: 6px; margin-right: 8px; }}
        .col-stat {{ width: 56px; flex: 0 0 56px; border-right: 1px solid {phosphor_color}; padding-right: 6px; margin-right: 8px; }}
        .col-from {{ width: 126px; flex: 0 0 126px; border-right: 1px solid {phosphor_color}; padding-right: 6px; margin-right: 8px; overflow: hidden; text-overflow: ellipsis; }}
        .col-subj {{ width: 210px; flex: 0 0 210px; border-right: 1px solid {phosphor_color}; padding-right: 6px; margin-right: 8px; overflow: hidden; }}
        .col-time {{ width: 128px; flex: 0 0 128px; }}
        .retro-msg {{
            border: 1px solid {phosphor_color};
            padding: 14px 16px;
            margin: 10px 0;
            background-color: #0e150e;
            white-space: pre-wrap;
            line-height: 1.65;
        }}
        .stTextInput input, .stTextArea textarea, .stNumberInput input {{
            background-color: #050805 !important;
            color: {phosphor_color} !important;
            border: 1px solid {phosphor_color} !important;
            font-family: "Courier New", Consolas, Monaco, monospace !important;
        }}
        .stButton button {{
            background-color: #090d09 !important;
            color: {phosphor_color} !important;
            border: 1px solid {phosphor_color} !important;
            font-family: "Courier New", Consolas, Monaco, monospace !important;
        }}
        .stButton button:hover {{
            background-color: {phosphor_color} !important;
            color: #090d09 !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    if "mails" not in st.session_state:
        st.session_state.mails = init_sample_mails()
    if "selected_idx" not in st.session_state:
        st.session_state.selected_idx = 0
    if "user_handle" not in st.session_state:
        st.session_state.user_handle = "COURIER_01"
    if "phosphor" not in st.session_state:
        st.session_state.phosphor = "#33ff66"
    if "poll_cursor" not in st.session_state:
        st.session_state.poll_cursor = 0
    if "poll_status" not in st.session_state:
        st.session_state.poll_status = ""

    apply_retro_theme(st.session_state.phosphor)

    st.markdown("### *** RUIN-RELAY TERMINAL // 21XX ***")
    st.caption(f"LINK: {st.session_state.user_handle} | LINE: UNSTABLE | MODE: LEGACY-MAIL")

    with st.expander("CONFIG / HANDLE"):
        col_left, col_right = st.columns(2)
        with col_left:
            selected_color = st.radio(
                "DISPLAY PHOSPHOR",
                options=["#33ff66", "#ffb000"],
                index=0 if st.session_state.phosphor == "#33ff66" else 1,
                format_func=lambda c: "GREEN CRT (P31)" if c == "#33ff66" else "AMBER CRT (P3)",
            )
            if selected_color != st.session_state.phosphor:
                st.session_state.phosphor = selected_color
                st.rerun()
        with col_right:
            handle = st.text_input("YOUR HANDLE", value=st.session_state.user_handle)
            if handle.strip() and handle.strip().upper() != st.session_state.user_handle:
                st.session_state.user_handle = handle.strip().upper()
                st.rerun()

        if st.button("初期ログを復元"):
            st.session_state.mails = init_sample_mails()
            st.session_state.selected_idx = 0
            st.session_state.poll_cursor = 0
            st.session_state.poll_status = ""
            st.rerun()

    tab_inbox, tab_compose = st.tabs(["[1] INBOX", "[2] COMPOSE"])

    with tab_inbox:
        col_poll, col_rem = st.columns([1, 2])
        with col_poll:
            poll_clicked = st.button("CHECK MAIL")
        with col_rem:
            remaining = max(0, len(POOL_MAILS) - st.session_state.poll_cursor)
            st.caption(f"QUEUED PACKETS: {remaining}")

        if poll_clicked:
            idx = st.session_state.poll_cursor
            if idx < len(POOL_MAILS):
                incoming = POOL_MAILS[idx]
                st.session_state.mails.insert(
                    0,
                    MailMessage(
                        sender=incoming.sender,
                        recipient=st.session_state.user_handle,
                        subject=incoming.subject,
                        body=incoming.body,
                        timestamp=datetime.now().strftime("21XX-%m-%d %H:%M"),
                        is_read=False,
                    ),
                )
                st.session_state.poll_cursor += 1
                st.session_state.selected_idx = 0
                st.session_state.poll_status = f"POLLING... 1 NEW PACKET FROM {incoming.sender}."
            else:
                st.session_state.poll_status = "POLLING... NO NEW PACKETS ON RELAY."
            st.rerun()

        if st.session_state.poll_status:
            st.markdown(
                f'<div class="retro-msg">{st.session_state.poll_status}</div>',
                unsafe_allow_html=True,
            )

        mails: list[MailMessage] = st.session_state.mails
        if not mails:
            st.markdown('<div class="retro-msg">NO MAIL IN BUFFER.</div>', unsafe_allow_html=True)
        else:
            header_html = (
                '<div class="mail-row mail-header">'
                '<div class="col-no">NO.</div>'
                '<div class="col-stat">STAT</div>'
                '<div class="col-from">FROM</div>'
                '<div class="col-subj">SUBJECT</div>'
                '<div class="col-time">TIME</div>'
                "</div>"
            )
            rows_html: list[str] = [header_html]
            for idx, m in enumerate(mails, start=1):
                stat = "READ" if m.is_read else "*NEW"
                subj = m.formatted_subject()
                row = (
                    '<div class="mail-row">'
                    f'<div class="col-no">{idx}</div>'
                    f'<div class="col-stat">{stat}</div>'
                    f'<div class="col-from">{m.sender}</div>'
                    f'<div class="col-subj">{subj}</div>'
                    f'<div class="col-time">{m.timestamp}</div>'
                    "</div>"
                )
                rows_html.append(row)
            st.markdown(f'<div class="mail-table">{"".join(rows_html)}</div>', unsafe_allow_html=True)

            max_idx = len(mails) - 1
            if st.session_state.selected_idx > max_idx:
                st.session_state.selected_idx = 0

            chosen_num = st.number_input(
                "OPEN MAIL NO.",
                min_value=1,
                max_value=len(mails),
                value=st.session_state.selected_idx + 1,
                step=1,
            )
            st.session_state.selected_idx = int(chosen_num) - 1
            target = mails[st.session_state.selected_idx]
            target.is_read = True

            detail = (
                "----------- MESSAGE BUFFER -----------\n"
                f"FROM   : {target.sender}\n"
                f"TO     : {target.recipient}\n"
                f"SUBJECT: {target.formatted_subject()}  (RAW: {target.subject})\n"
                f"DATE   : {target.timestamp}\n"
                "------------------------------------\n"
                f"{target.body}"
            )
            st.markdown(f'<div class="retro-msg">{detail}</div>', unsafe_allow_html=True)

            if st.button("DELETE THIS MAIL"):
                mails.pop(st.session_state.selected_idx)
                st.session_state.selected_idx = 0
                st.rerun()

    with tab_compose:
        with st.form("compose_form", clear_on_submit=True):
            to_user = st.text_input("TO (HANDLE)", value="BAR_COUNTER")
            subject = st.text_input("SUBJECT", placeholder="例: 中継回線のテスト")
            body = st.text_area("BODY", height=120, placeholder="本文を入力...")
            submitted = st.form_submit_button("TRANSMIT MAIL")
            if submitted and subject.strip() and body.strip():
                now_str = datetime.now().strftime("21XX-%m-%d %H:%M")
                st.session_state.mails.insert(
                    0,
                    MailMessage(
                        sender=st.session_state.user_handle,
                        recipient=to_user.strip().upper() or "ALL",
                        subject=subject.strip(),
                        body=body.strip(),
                        timestamp=now_str,
                        is_read=False,
                    ),
                )
                st.success("TRANSMISSION COMPLETE. ADDED TO BUFFER.")


if __name__ == "__main__":
    main()