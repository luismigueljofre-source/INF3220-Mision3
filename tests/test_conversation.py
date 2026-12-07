from cheapgpt.chat.conversation import MAX_HISTORY_MESSAGES, Conversation


def test_add_user_and_bot_messages():
    conversation = Conversation()
    assert conversation.messages == []
    conversation.add_user_message("hola")
    conversation.add_bot_message("hola de vuelta")
    assert [(m.role, m.content) for m in conversation.messages] == [
        ("user", "hola"),
        ("assistant", "hola de vuelta"),
    ]


def test_caps_history_to_max_messages():
    conversation = Conversation()
    for i in range(MAX_HISTORY_MESSAGES + 5):
        conversation.add_user_message(f"mensaje {i}")
    messages = conversation.messages
    assert len(messages) == MAX_HISTORY_MESSAGES
    assert messages[-1].content == f"mensaje {MAX_HISTORY_MESSAGES + 4}"


def test_messages_property_is_a_copy():
    conversation = Conversation()
    conversation.messages.append("algo")
    assert conversation.messages == []
