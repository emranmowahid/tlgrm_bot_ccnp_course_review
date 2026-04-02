import datetime
import sqlite3

conn = sqlite3.connect('mydb.db')
cursor = conn.cursor()
def create_table():
    cursor.execute('''
    create table if not exists emran (
    id integer primary key autoincrement,
    section text,
    is_read int default 0,
    read_data timestamp,
    date_start timestamp default '2026-04-02'
    )
    ''')
    conn.commit()
    conn.close()

def add_new_section(new_section):
    conn = sqlite3.connect('mydb.db')
    cursor = conn.cursor()
    cursor.execute('''
    insert into emran (section) values (?)
    ''', (new_section,))
    conn.commit()
    conn.close()

def delete_section(section):
    conn = sqlite3.connect('mydb.db')
    cursor = conn.cursor()
    cursor.execute('''
    delete from emran where section = ?''', (section,))
    conn.commit()
    conn.close()

def fetch_not_read():
    conn = sqlite3.connect('mydb.db')
    cursor = conn.cursor()

    cursor.execute('select * from emran where is_read = ?', (0,))
    rows = cursor.fetchall()
    conn.close()
    return rows

def fetch_num_read():
    conn = sqlite3.connect('mydb.db')
    cursor = conn.cursor()

    cursor.execute('select * from emran where is_read = ?', (1,))
    rows = cursor.fetchall()
    conn.close()
    i = 0
    for row in rows:
        i += 1
    return i

def fetch_num_not_read():
    conn = sqlite3.connect('mydb.db')
    cursor = conn.cursor()

    cursor.execute('select * from emran where is_read = ?', (0,))
    rows = cursor.fetchall()
    conn.close()
    i = 0
    for row in rows:
        i += 1
    return i

def fetch_num_all():
    conn = sqlite3.connect('mydb.db')
    cursor = conn.cursor()

    cursor.execute('select * from emran')
    rows = cursor.fetchall()
    conn.close()
    i = 0
    for row in rows:
        i += 1
    return i

def update_read(id):
    conn = sqlite3.connect('mydb.db')
    cursor = conn.cursor()
    cursor.execute('update emran set is_read = ? where id = ?', (1, id,))
    cursor.execute('update emran set read_data = ? where id = ?', (datetime.datetime.now(), id,))
    conn.commit()
    conn.close()

def fetch_first_date():
    conn = sqlite3.connect('mydb.db')
    cursor = conn.cursor()
    cursor.execute('select date_start from emran')
    result = cursor.fetchall()
    conn.commit()
    conn.close()
    return datetime.datetime.strptime(result[0][0], '%Y-%m-%d')
