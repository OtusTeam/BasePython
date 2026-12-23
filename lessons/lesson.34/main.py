import asyncio
from itertools import cycle

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import Session as SessionType, joinedload, selectinload

from models import Base, engine, session_factory, User, Post, Tag, async_session


async def create_users(
    session: AsyncSession,
):
    ann = User(username="ann")
    john = User(username="john")
    alice = User(username="alice", email="alice@example.com")
    bob = User(username="bob", email="bob@example.com")
    users = [ann, bob, alice, john]
    session.add_all(users)
    print("users to create:", users)
    await session.commit()
    # await session.refresh(ann)
    # await session.refresh(john)
    print("created users:", users)


async def show_posts_with_authors(
    session: AsyncSession,
):
    statement = (
        select(Post)
        .options(
            joinedload(Post.user, innerjoin=True),
        )
        .order_by(Post.id)
    )
    posts = (await session.scalars(statement)).all()
    for post in posts:
        print(post)
        print(" @", post.user)


async def show_users_with_posts(
    session: AsyncSession,
):
    statement = (
        select(User)
        .where(User.email.is_(None))
        .options(
            selectinload(User.posts),
        )
        .order_by(User.id)
    )

    result = await session.scalars(statement)
    users = result.all()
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


posts_titles = [
    "Python FastAPI Intro",
    "Python Django Intro",
    "Go Intro",
    "JS Intro",
    "Python lesson",
    "Go lesson",
    "Python news",
]

tags_name_create: set[str] = {
    # each word is a new tag
    tag_name.strip()
    for post_title in posts_titles
    for tag_name in post_title.split()
}


def create_tags(
    session: SessionType,
):
    tags = [Tag(name=name) for name in tags_name_create]
    print(tags)
    session.add_all(tags)
    session.commit()


async def create_posts(
    session: AsyncSession,
):
    result = await session.scalars(
        select(User).order_by(User.id).offset(1),
    )
    users = result.all()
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
    await session.commit()


def auto_assign_new_tags_to_posts(
    session: SessionType,
):
    all_tags = session.scalars(select(Tag)).all()
    all_posts = session.scalars(
        select(Post).options(
            selectinload(Post.tags),
        ),
    ).all()
    tag_name_to_tag: dict[str, Tag] = {
        # tag's name to tag
        tag.name.lower(): tag
        for tag in all_tags
    }
    for post in all_posts:
        post_title = post.title.lower()
        for title_word in post_title.split():
            tag = tag_name_to_tag.get(title_word.strip())
            if tag is None:
                continue
            if tag not in post.tags:
                post.tags.append(tag)
                print("added tag", tag, "to post", post.title)

    session.commit()


def show_posts_with_tags(
    session: SessionType,
):
    posts = session.scalars(
        select(Post)
        .options(
            selectinload(Post.tags),
        )
        .order_by(Post.id),
    ).all()

    for post in posts:
        print(post.title)
        print("- ", [tag.name for tag in post.tags])


def show_posts_with_certain_tags(
    session: SessionType,
):
    stmt = (
        select(Post)
        .join(Post.tags)
        .where(
            Post.title.ilike("%py%"),
            Tag.name == "Intro",
        )
        .options(
            selectinload(Post.tags),
        )
        .order_by(Post.id)
    )
    posts = session.scalars(stmt).all()

    for post in posts:
        print(post.title)


def show_users_with_posts_with_certain_tags(
    session: SessionType,
):
    stmt = (
        select(User)
        .join(User.posts)
        .join(Post.tags)
        .where(
            User.email.is_not(None),
            Post.title.ilike("%py%"),
            Tag.name == "Intro",
        )
        .options(
            selectinload(User.posts).selectinload(Post.tags),
        )
        .order_by(User.id)
    )
    users = session.scalars(stmt).all()

    for user in users:
        print(user)
        for post in user.posts:
            print("- ", post.title)
            print("  •", [tag.name for tag in post.tags])


async def main():
    async with async_session() as session:
        await create_users(session)
        await create_posts(session)
        # create_tags(session)
        # auto_assign_new_tags_to_posts(session)
        await show_posts_with_authors(session)
        await show_users_with_posts(session)
        # show_users_with_certain_posts(session)
        # show_posts_with_tags(session)
        # show_posts_with_certain_tags(session)
        # show_users_with_posts_with_certain_tags(session)


if __name__ == "__main__":
    asyncio.run(main())
