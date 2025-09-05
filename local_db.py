import sqlite3
conn = sqlite3.connect('local.db')
c = conn.cursor()
c.execute('''
	CREATE TABLE IF NOT EXISTS users(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	name TEXT,
	email TEXT);
	''')
c.execute('''
	CREATE TABLE IF NOT EXISTS change_log(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	table_name TEXT,
	row_id INTEGER,
	operation TEXT,
	time DATETIME,
	old_value TEXT,
	new_value TEXT);
	''')
c.execute('''
	CREATE TRIGGER user_insert
	AFTER INSERT ON users
	BEGIN
	INSERT INTO change_log(
	table_name,row_id,operation,time,old_value,new_value)
	VALUES ("users",NEW.id,"INSERT",CURRENT_TIMESTAMP,NULL,NEW.name || '|' || NEW.email);END;
	''')
c.execute('''
	CREATE TRIGGER user_delete
	AFTER delete ON users
	BEGIN
	INSERT INTO change_log(
	table_name,row_id,operation,time,old_value,new_value)
	VALUES ("users",OLD.id,"DELETE",CURRENT_TIMESTAMP,OLD.name || '|' || OLD.email,NULL);END;
	''')
c.execute('''
	CREATE TRIGGER user_update
	AFTER UPDATE ON users
	BEGIN
	INSERT INTO change_log(
	table_name,row_id,operation,time,old_value,new_value)
	VALUES ("users",OLD.id,"UPDATE",CURRENT_TIMESTAMP,OLD.name || '|' || OLD.email,NEW.name || '|' || NEW.email);END;
	''')
conn.commit()
conn.close()
