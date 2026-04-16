import pymysql


DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "//LJLac5201314",
    "database": "douban_movie",
    "charset": "utf8mb4"
}

def save_movie(title, rating):
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
        sql = """
              INSERT INTO movie2 (title, rating)
              VALUES (%s, %s) \
              """
        cursor.execute(sql,(title,rating))
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print("入库失败", e)
        return False
