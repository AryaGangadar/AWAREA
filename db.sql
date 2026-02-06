create database awarea_db character set utf8mb4 collate utf8mb4_general_ci;
create user 'awarea_user '@' localhost' identified by 'R010524';
grant all privileges on awarea_db.* to 'awarea_user'@'localhost';
flush privileges