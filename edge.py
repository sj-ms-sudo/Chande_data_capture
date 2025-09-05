import sqlite3
conn = sqlite3.connect('local.db')
c = conn.cursor()
def show_log():
	c.execute('SELECT * FROM change_log')
	for row in c.fetchall():
		print(row)	
def user_table():
	c.execute('SELECT * FROM users')
	for row in c.fetchall():
		print(row)
def insert(name,email):
	c.execute('INSERT INTO users(name,email)VALUES(?,?)',(name,email))
	conn.commit()
def update(name,email):
	c.execute('UPDATE users SET email = ? WHERE name = ?',(email,name))
	conn.commit()
def delete(name):
	c.execute('DELETE FROM users WHERE name = ?',(name,))
	conn.commit()
if __name__ == '__main__':
	while True:
		print("1.Show log \n2.Insert\n3.Update\n4.Delete\n5.View user table\n6.Exit")
		n = input()
		if n == '1' or n.lower().strip()=='show log':
			show_log()
		elif n=='2' or n.lower().strip() =="insert":
			print("Enter your name ")
			name = input()
			print("Enter your email ")
			email = input()
			insert(name,email)
		elif n=='3' or n.lower().strip() == "update":
			print('Only email can be updated')
			print("Enter your name")
			name = input()
			print("Enter the new email")
			email = input()
			update(name,email)
		elif n=='4' or n.lower().strip()=="delete":
			print('Enter the name to delete data')
			name = input()
			delete(name)
		elif n=='5' or n.lower().strip()=="view user table":
			user_table()
		elif n=='6' or n.lower().strip()=="exit":
			break
		else:
			print("Input error")
		print('_-_-'*50)
conn.close()
