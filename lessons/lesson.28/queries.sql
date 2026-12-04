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
