from itertools import cycle

from sqlalchemy import select
from sqlalchemy.orm import Session as SessionType, joinedload, selectinload

from models import Base, engine, Session, User, Post


def create_tables():
    print("tables:", Base.metadata.tables)
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def create_users(
    session: SessionType,
):
    ann = User(username="ann")
    john = User(username="john")
    alice = User(username="alice", email="alice@example.com")
    bob = User(username="bob", email="bob@example.com")
    session.add_all([ann, bob, alice, john])
    session.commit()


def create_posts(
    session: SessionType,
):
    users = session.scalars(
        select(User).order_by(User.id).offset(1),
    ).all()
    posts_titles = [
        "Foo Bar",
        "Python",
        "Go",
        "PyCharm",
        "JS",
    ]
    posts = [
        Post(
            title=title,
            user=user,
        )
        for title, user in zip(
            posts_titles,
            cycle(users),
        )
    ]
    session.add_all(posts)
    session.commit()


def show_posts_with_authors(
    session: SessionType,
):
    statement = (
        select(Post)
        .options(
            joinedload(Post.user, innerjoin=True),
        )
        .order_by(Post.id)
    )
    posts = session.scalars(statement).all()
    for post in posts:
        print(post)
        print(" @", post.user)


def show_users_with_posts(
    session: SessionType,
):
    statement = (
        select(User)
        .where(User.email.is_(None))
        .options(
            selectinload(User.posts),
        )
        .order_by(User.id)
    )

    users = session.scalars(statement).all()
    for user in users:
        print(user)
        print(" :", user.posts)


def show_users_with_certain_posts(
    session: SessionType,
):
    statement = (
        select(User)
        .join(User.posts)
        .where(
            User.email.is_not(None),
            Post.title.ilike("%py%"),
        )
        .options(
            selectinload(User.posts),
        )
        .order_by(User.id)
    )

    users = session.scalars(statement).all()
    for user in users:
        print(user)
        print(" :", user.posts)


def main():
    # create_tables()
    with Session() as session:
        # create_users(session)
        # create_posts(session)
        # show_posts_with_authors(session)
        # show_users_with_posts(session)
        show_users_with_certain_posts(session)


if __name__ == "__main__":
    main()
