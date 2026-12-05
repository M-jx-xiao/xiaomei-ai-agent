import os
import pymysql
from dotenv import load_dotenv

load_dotenv()

def get_conn():
    return pymysql.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD"),
        database="xiaomei_mall",
        charset="utf8mb4",
    )

def init_db():
    conn = get_conn()
    with conn.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id VARCHAR(32) PRIMARY KEY,
                owner VARCHAR(50),
                item VARCHAR(100),
                status VARCHAR(100),
                express VARCHAR(100)
            )
        """)
        sample_orders = [
            ("1001", "张三", "纯棉卫衣", "已发货", "顺丰 SF123456"),
            ("1002", "李四", "运动跑鞋", "未发货（仓库备货中）", "暂无"),
            ("1003", "张三", "碳板跑鞋", "已签收10天", "中通"),
            ("1004", "李四", "无线耳机", "已发货", "京东 JD666888"),
        ]
        cursor.executemany(
            "REPLACE INTO orders (order_id, owner, item, status, express) VALUES (%s, %s, %s, %s, %s)",
            sample_orders,
        )
    conn.commit()
    conn.close()

def get_order(order_id, current_user):
    conn = get_conn()
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT owner, item, status, express FROM orders WHERE order_id = %s",
            (order_id,),
        )
        row = cursor.fetchone()
    conn.close()

    if not row:
        return "未找到该订单号，请核对后再试"

    owner, item, status, express = row
    if owner != current_user:
        return "权限拒绝：该订单不属于当前登录账号，无法查看"

    return f"订单 {order_id}｜商品：{item}｜状态：{status}｜物流：{express}"

init_db()

if __name__ == "__main__":
    print(get_order("1001", "张三"))
    print(get_order("1002", "张三"))
    print(get_order("1004", "李四"))