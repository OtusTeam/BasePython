SELECT users.id
     , users.username
     , users.email
     , users.full_name
FROM users
WHERE users.email IS NULL
  AND (
    lower(users.full_name) LIKE lower('%john%')
        OR lower(users.username) LIKE lower('%john%')
    )


--

SELECT posts.title
     , posts.body
     , posts.user_id
     , posts.id
FROM posts
ORDER BY posts.id;



SELECT posts.title
     , posts.body
     , posts.user_id
     , posts.id
     , users_1.username
     , users_1.email
     , users_1.full_name
     , users_1.id AS id_1
FROM posts
         LEFT OUTER JOIN users AS users_1
                         ON users_1.id = posts.user_id
ORDER BY posts.id;

SELECT posts.title
     , posts.body
     , posts.user_id
     , posts.id
     , users_1.username
     , users_1.email
     , users_1.full_name
     , users_1.id AS id_1
FROM posts
         JOIN users AS users_1
              ON users_1.id = posts.user_id
ORDER BY posts.id;

--
--

SELECT users.username
     , users.email
     , users.full_name
     , users.id
FROM users
WHERE users.email IS NULL
ORDER BY users.id;


SELECT posts.user_id
     , posts.title
     , posts.body
     , posts.id
FROM posts
WHERE posts.user_id IN (1, 4);

--
SELECT users.username
     , users.id
     , posts.title
FROM users
         JOIN posts ON users.id = posts.user_id
WHERE users.email IS NOT NULL
  AND lower(posts.title) LIKE lower('%py%')
ORDER BY users.id;

SELECT posts.user_id
     , posts.title
     , posts.body
     , posts.id
FROM posts
WHERE posts.user_id IN (2, 3);


--
--
--

SELECT posts.title
--      , posts.body
--      , posts.user_id
     , posts.id
FROM posts
ORDER BY posts.id;

SELECT posts_tags_association.post_id
     , tags.name
     , tags.created_at
FROM posts_tags_association
         JOIN tags ON tags.name = posts_tags_association.tag_name
WHERE posts_tags_association.post_id IN (1, 2, 3, 4, 5, 6, 7);



--
--
--


SELECT posts.title
--      , posts.body
     , posts.user_id
     , posts.id
    , tags.name
FROM posts
     JOIN posts_tags_association AS posts_tags_association_1
         ON posts.id = posts_tags_association_1.post_id
     JOIN tags ON tags.name = posts_tags_association_1.tag_name
WHERE posts.title ILIKE '%py%'
  AND tags.name = 'Intro'
ORDER BY posts.id;

SELECT posts_tags_association.post_id
     , tags.name
     , tags.created_at
FROM posts_tags_association
         JOIN tags ON tags.name = posts_tags_association.tag_name
WHERE posts_tags_association.post_id IN (1, 2)
