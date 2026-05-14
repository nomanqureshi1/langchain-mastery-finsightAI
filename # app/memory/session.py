from langchain_community.chat_message_histories import RedisChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
import os

def get_history(session_id: str):
    return RedisChatMessageHistory(
        session_id=f"finsight:session:{session_id}",
        url=os.environ["REDIS_URL"],
        ttl=60 * 60 * 24 * 30,  # 30 days
    )

def with_session_memory(chain):
    return RunnableWithMessageHistory(
        chain,
        get_history,
        input_messages_key="input",
        history_messages_key="history",
    )
