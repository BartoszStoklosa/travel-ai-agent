from db import User, Conversation, ChatInteraction, DataBase

def test_add_chat_interaction(tmp_db_path):
    # initialize DB in temp path
    db = DataBase(db_path=tmp_db_path)
    engine = db.init_db()

    # create session
    session = db.get_session()

    # create user and conversation
    user = User(name="tester")
    session.add(user)
    session.commit()
    session.refresh(user)

    conv = Conversation(user_id=user.id, title="test conv")
    session.add(conv)
    session.commit()
    session.refresh(conv)

    # add chat interaction
    interaction = ChatInteraction(conversation_id=conv.id, role="user", message="Hello")
    session.add(interaction)
    session.commit()
    session.refresh(interaction)

    # assert saved
    assert interaction.id is not None
    fetched = session.get(ChatInteraction, interaction.id)
    assert fetched is not None
    assert fetched.message == "Hello"
