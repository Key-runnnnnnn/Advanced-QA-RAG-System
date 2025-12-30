import os
import pandas as pd
from typing import Tuple, Sequence
from pathlib import Path
from datetime import datetime, date
from zoneinfo import ZoneInfo


class Memory:

    @staticmethod
    def write_chat_history_to_file(
        gradio_chatbot: Sequence[Tuple[str, str]],
        thread_id: str,
        folder_path: str,
        tz: str = "Asia/Kolkata",
    ) -> None:
        if not gradio_chatbot:
            return

        # Get last two messages (user and assistant)
        if len(gradio_chatbot) >= 2:
            user_msg = gradio_chatbot[-2]
            bot_msg = gradio_chatbot[-1]

            # Handle new Gradio 6.x dict format with 'role' and 'content'
            if isinstance(user_msg, dict):
                user = user_msg.get("content", "")
                bot = bot_msg.get("content", "") if isinstance(
                    bot_msg, dict) else ""
            else:
                # Fallback for tuple format
                user = user_msg[0] if len(user_msg) > 0 else ""
                bot = bot_msg[1] if len(bot_msg) > 1 else ""
        else:
            return

        out_dir = Path(folder_path)
        out_dir.mkdir(parents=True, exist_ok=True)

        today_str = date.today().strftime("%Y-%m-%d")
        ts_str = datetime.now(ZoneInfo(tz)).strftime("%H:%M:%S")
        file_path = out_dir / f"{today_str}.csv"

        row = pd.DataFrame([[thread_id, ts_str, user, bot]],
                           columns=["thread_id", "timestamp", "user_query", "response"])

        write_header = not file_path.exists()
        row.to_csv(file_path, mode="a", header=write_header,
                   index=False, encoding="utf-8")
