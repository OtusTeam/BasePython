SELECT 1;
SELECT version();
select 'hello world';

create table users (
  "id" BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  "name" text NOT NULL UNIQUE CHECK (length("name") <= 32)
);

INSERT INTO users ("name") VALUES ('bob'), ('alice');

INSERT INTO users ("name")
VALUES ('kyle'), ('kate')
RETURNING "id", "name";

select * from users;

delete from users where "name" = 'bob'
RETURNING "id";

INSERT INTO users ("name") VALUES ('bob')
RETURNING "id", "name";

SELECT uuidv7();
select UUID_EXTRACT_TIMESTAMP('01a232bf-0788-7000-8676-fb9716706f05'::uuid);

create table posts (
  "id" UUID PRIMARY KEY DEFAULT uuidv7(),
  title text NOT NULL CHECK (length("title") <= 100),
  body text NOT NULL DEFAULT ''
);

insert into posts (title, body)
VALUES ('Python Intro', ''),
('SQL Intro', DEFAULT),
('DB Intro', 'Some SQL dbs')
RETURNING "id", title, body;

SELECT * FROM posts;

ALTER TABLE posts
add COLUMN author_id BIGINT REFERENCES users("id");

update posts
set author_id = 5
where title ILIKE '%python%'
RETURNING "id", title, author_id;

SELECT * FROM posts
ORDER BY "id";


SELECT * FROM posts
WHERE author_id IS NOT NULL
ORDER BY "id";


SELECT * FROM posts
WHERE author_id IS NULL
ORDER BY "id";


update posts
set author_id = 0
where title ILIKE '%python%'
RETURNING "id", title, author_id;


update posts
set author_id = 6
where title ILIKE '%sql%'
RETURNING "id", title, author_id;

delete from users
where "id" = 5;

SELECT posts.id
, UUID_EXTRACT_TIMESTAMP(posts.id) as "created at"
, posts.title
, u.name
FROM posts
LEFT JOIN users u ON posts.author_id = u.id
ORDER BY posts.title, posts.id;
